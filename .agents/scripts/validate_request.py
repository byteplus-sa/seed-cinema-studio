from __future__ import annotations

import argparse
import hashlib
import importlib
import json
import math
import re
import subprocess
import sys
from dataclasses import asdict, dataclass
from datetime import UTC, date, datetime
from pathlib import Path
from types import ModuleType
from typing import Any
from urllib.parse import unquote

from jsonschema import Draft202012Validator, FormatChecker
from jsonschema.exceptions import SchemaError
from jsonschema.protocols import Validator
from referencing import Registry
from referencing.exceptions import Unresolvable
from ruamel.yaml import YAML
from ruamel.yaml.error import YAMLError

SCHEMA_ROOT = Path(__file__).resolve().parents[1] / "contracts/schemas"
BOARD_DIRECTORY = re.compile(r"(?:^|/)scenes/scene-\d{2,}/board/", re.IGNORECASE)
BOARD_FILE = re.compile(
    r"^s\d{2,}_(?:"
    r"sh\d{3}_p\d{3}_t\d{2}_v\d{2}\.(?:png|jpe?g|webp)"
    r"|sh\d{3}_board_t\d{2}_v\d{2}\.(?:png|jpe?g|webp)"
    r"|kf\d{2}_board(?:_t\d{2})?_v\d{2}\.(?:png|jpe?g|webp)"
    r"|sheet_pg\d{2}_v\d{2}\.[a-z0-9]+"
    r"|overview_v\d{2}\.[a-z0-9]+"
    r"|animatic_v\d{2}\.[a-z0-9]+"
    r")$",
    re.IGNORECASE,
)
BOARD_EXEMPT_MODEL = re.compile(r"(?:^|-)seedream(?:-|$)")
LEGACY_20_MODELS = frozenset((
    "dreamina-seedance-2-0-260128", "dreamina-seedance-2-0-fast-260128",
    "dreamina-seedance-2-0-mini-260615",
))
EXECUTION_STAGES = ("ordinary_preview", "ordinary_final", "direct_final", "native_draft", "promotion")
NATIVE_DRAFT_MODELS = frozenset((
    "dreamina-seedance-2-5-260628", "dreamina-seedance-2-5-premium-260915",
))
DESTINATION_FIELDS = ("provider", "model", "operation", "transport", "tool_schema_revision")


def is_board_artifact(path: str) -> bool:
    normalized = path.replace("\\", "/")
    return bool(
        BOARD_DIRECTORY.search(normalized)
        or BOARD_FILE.match(normalized.rsplit("/", 1)[-1])
    )


def board_guard_applies(model: str, allow_board_references: bool) -> bool:
    name = model.lower()
    exempt = bool(BOARD_EXEMPT_MODEL.search(name)) and "seedance" not in name
    return not allow_board_references and not exempt


@dataclass(frozen=True)
class Finding:
    rule_id: str
    message: str
    path: str = ""
    severity: str = "error"
    line: int = 0


@dataclass(frozen=True)
class RecoveryDecision:
    action: str
    task_id: str | None = None
    reason: str = ""


def contained_path(root: Path, value: str) -> Path:
    if (
        not isinstance(value, str)
        or not value
        or Path(value).is_absolute()
        or ".." in Path(value).parts
    ):
        raise ValueError("Expected a project-relative path without traversal")
    path = (root / value).resolve()
    if not path.is_relative_to(root.resolve()) or not path.is_file():
        raise ValueError("Path must resolve to an existing file within the project")
    return path


def schema_findings(
    value: Any, name: str, *, candidate: bool = False
) -> list[Finding]:
    schema = json.loads((SCHEMA_ROOT / name).read_text())
    validator: Validator = Draft202012Validator(schema, format_checker=FormatChecker())
    if name == "generation-request.schema.json" and isinstance(value, dict):
        version = value.get("schema_version")
        if version in (1, 2, 3):
            validator = validator.evolve(schema={"$ref": f"#/$defs/requestV{version}"})
    if (
        name == "production-decision.schema.json" and isinstance(value, dict)
        and value.get("schema_version") == 2
    ):
        validator = validator.evolve(schema={"$ref": "#/$defs/decisionV2"})
    return [
        Finding("schema.valid", error.message, ".".join(map(str, error.path)))
        for error in validator.iter_errors(value)
    ]


def production_context_module() -> ModuleType:
    scripts = str(Path(__file__).resolve().parent)
    if scripts not in sys.path:
        sys.path.insert(0, scripts)
    return importlib.import_module("production_context")


def operational_context(
    root: Path, *, unit_id: str | None = None, production_scope: bool = False,
    context: Any = None,
) -> Any:
    module = production_context_module()
    if production_scope and unit_id is not None:
        raise ValueError("Production scope cannot select a unit")
    if context is not None:
        if getattr(context, "_candidate_manifest", None) is not None:
            raise ValueError("Candidate contexts cannot authorize operational work")
        if getattr(context, "legacy", False):
            if module.has_production_manifest(root):
                raise ValueError("Legacy context cannot authorize scoped production")
            return module.resolve_context(root)
        identity = context if isinstance(context, dict) else context.identity()
        if schema_findings(identity, "production-context.schema.json"):
            raise ValueError("Invalid typed production context")
        module.validate_record_context(
            root, identity,
            unit_id=unit_id if unit_id is not None else identity.get("unit_id"),
            kind="production" if production_scope else identity["kind"],
        )
        if identity["kind"] == "production":
            return module.resolve_production_context(root)
        return module.resolve_context(root, identity["unit_id"])
    return (
        module.resolve_production_context(root) if production_scope
        else module.resolve_context(root, unit_id)
    )


def record_scope_findings(
    root: Path, record: dict[str, Any], *, context: Any = None,
    unit_id: str | None = None, production_scope: bool = False,
    decision: bool = False,
) -> list[Finding]:
    module = production_context_module()
    scoped = record.get("schema_version") == (2 if decision else 3)
    if not module.has_production_manifest(root):
        if scoped or "context" in record or unit_id is not None or production_scope:
            return [Finding("production.context_hash", "Scoped work requires an active production manifest")]
        return []
    try:
        current = operational_context(
            root, unit_id=unit_id, production_scope=production_scope, context=context,
        )
        if not scoped:
            raise ValueError("Unscoped history cannot be reinterpreted on an active unit layout")
        module.validate_record_context(
            root, record.get("context"), unit_id=current.unit_id,
            kind=current.identity()["kind"],
        )
        paths = (
            [record["subject_path"]] if decision else
            [record["prompt_file"], record.get("extensions", {}).get("expected_output")]
        )
        for relative in paths:
            if relative is None:
                continue
            path = Path(relative)
            resolved = (root / path).resolve()
            if path.is_absolute() or ".." in path.parts or not resolved.is_relative_to(root.resolve()):
                raise ValueError("Scoped artifact path escapes production")
            parts = resolved.relative_to(root.resolve()).parts
            kind = current.identity()["kind"]
            if kind == "production":
                if parts and parts[0] in ("scenes", "units", "studio"):
                    raise ValueError("Production canon cannot own unit artifacts")
                if decision and record["decision_type"] != "variant_selection":
                    raise ValueError("Production context authorizes canon, not unit stage locks")
            elif len(parts) > 1 and (
                (parts[0] == "scenes" and parts[1] not in current.scene_ids)
                or (parts[0] == "units" and parts[1] != current.unit_id)
            ):
                raise ValueError("Artifact belongs to a foreign unit")
            elif parts and parts[0] == "elements":
                raise ValueError("Shared canon requires explicit production scope")
        if decision and current.unit_brief is not None:
            brief = current.unit_brief.relative_to(root.resolve()).as_posix()
            if record["upstream_sha256"].get(brief) != hashlib.sha256(current.unit_brief.read_bytes()).hexdigest():
                raise ValueError("Unit decision requires its current unit brief upstream hash")
        if decision and (root / "task_ids.json").exists():
            registry = json.loads(contained_path(root, "task_ids.json").read_text())
            if schema_findings(registry, "task-registry.schema.json"):
                raise ValueError("Cannot verify selection against an invalid task registry")
            subject = (root / record["subject_path"]).resolve()
            for task in registry["tasks"]:
                output = task.get("extensions", {}).get("expected_output")
                if (
                    isinstance(output, str) and (root / output).resolve() == subject
                    and (task.get("schema_version") != 3 or task.get("context") != record["context"])
                ):
                    raise ValueError("Selection cannot reinterpret a foreign or unscoped operation")
    except (ValueError, TypeError, OSError, RuntimeError, YAMLError) as error:
        return [Finding("production.context_hash", str(error), "context")]
    return []


def candidate_scope_findings(
    root: Path, context: Any, *, manifest: str | Path, unit_id: str | None = None
) -> list[Finding]:
    findings = schema_findings(context, "production-context.schema.json")
    if findings:
        return findings
    if context["kind"] != "unit":
        return [Finding(
            "production.unsupported_scope",
            "unsupported production scope: shared canon fingerprint resolution is not implemented",
            "context",
        )]
    try:
        current = production_context_module().resolve_candidate_context(root, manifest, unit_id).identity()
        if context != current:
            return [Finding("production.context_hash", "Candidate scope is foreign or stale", "context")]
    except (ValueError, TypeError, OSError, RuntimeError, YAMLError) as error:
        return [Finding("production.context_hash", str(error), "context")]
    return []


def compute_request_hash(
    prompt_bytes: bytes,
    references: list[dict[str, Any]],
    model: str,
    operation: str,
    params: dict[str, Any],
    *,
    approval_mode: str | None = None,
    project_sha256: str | None = None,
    schema_version: int | None = None,
    context: dict[str, Any] | None = None,
    execution_profile: Any = None,
    execution_stage: str | None = None,
    ordinary_final: dict[str, Any] | None = None,
) -> str:
    if schema_version is not None and schema_version not in (1, 2, 3):
        raise ValueError("Unsupported request hash version")
    if context is not None and schema_version != 3:
        raise ValueError("Typed context requires explicit request hash version 3")
    if schema_version == 3:
        if schema_findings(context, "production-context.schema.json"):
            raise ValueError("Request hash version 3 requires valid typed context")
        if approval_mode is None or project_sha256 is None:
            raise ValueError("Request hash version 3 requires approval mode and project hash")
    body: dict[str, Any] = {
        "prompt_sha256": hashlib.sha256(prompt_bytes).hexdigest(),
        "model": model,
        "operation": operation,
        "params": params,
        "references": [
            {key: ref.get(key) for key in ("sha256", "role", "binding")}
            for ref in references
        ],
    }
    if approval_mode is not None or project_sha256 is not None:
        body["approval_mode"] = approval_mode
        body["project_sha256"] = project_sha256
        body["references"] = [
            {
                key: ref.get(key)
                for key in ("sha256", "role", "binding", "approval_evidence")
            }
            for ref in references
        ]
    if schema_version == 3:
        body["context"] = context
    if execution_profile is not None:
        body["execution_profile"] = execution_profile
    if execution_stage is not None:
        body["execution_stage"] = execution_stage
    if ordinary_final is not None:
        body["ordinary_final"] = ordinary_final
    return hashlib.sha256(
        json.dumps(
            body,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,
        ).encode()
    ).hexdigest()


def parse_frontmatter(text: str) -> dict[str, Any]:
    match = re.match(r"\A---\s*\n(.*?)\n---(?:\n|$)", text, re.DOTALL)
    if not match:
        raise ValueError("Expected YAML frontmatter")
    metadata = YAML(typ="safe").load(match.group(1))
    if not isinstance(metadata, dict):
        raise TypeError("Expected frontmatter mapping")
    return metadata


MARKET_LIST_FIELDS = ("subtitle_languages", "cultural_constraints", "content_limits", "unverified")
EPISODE_NUMBER_FIELDS = ("count", "duration_s", "max_recurring_cast")


def market_card_problems(metadata: dict[str, Any]) -> list[str]:
    market = metadata.get("market")
    episode = metadata.get("episode")
    problems: list[str] = []
    if market is not None:
        if not isinstance(market, dict):
            problems.append("market must be a mapping")
        else:
            languages = market.get("dialogue_languages")
            if languages is not None:
                entries = languages if isinstance(languages, list) else [None]
                if not all(isinstance(entry, dict) and entry.get("language") for entry in entries):
                    problems.append("market.dialogue_languages must list entries with a language")
            for field in MARKET_LIST_FIELDS:
                if market.get(field) is not None and not isinstance(market[field], list):
                    problems.append(f"market.{field} must be a list")
    if episode is not None:
        if not isinstance(episode, dict):
            problems.append("episode must be a mapping")
        else:
            for field in EPISODE_NUMBER_FIELDS:
                value = episode.get(field)
                if value is not None and (
                    isinstance(value, bool) or not isinstance(value, int | float) or value <= 0
                ):
                    problems.append(f"episode.{field} must be a positive number")
            aspect = episode.get("aspect")
            if aspect is not None and not re.fullmatch(r"\d+:\d+", str(aspect)):
                problems.append("episode.aspect must look like 9:16")
    return problems


def project_market_card_problems(root: Path) -> list[str]:
    text = contained_path(root, "project.md").read_text()
    metadata = parse_frontmatter(text) if text.startswith("---") else {}
    return market_card_problems(metadata)


def frontmatter(root: Path, relative: str) -> dict[str, Any]:
    return parse_frontmatter(contained_path(root, relative).read_text())


def project_review_mode(root: Path, *, context: Any = None) -> str:
    from production_profiles import review_mode

    module = production_context_module()
    if module.has_production_manifest(root):
        current = operational_context(root, context=context)
        settings = module.context_fingerprint_payload(current)["effective_settings"]
        return review_mode(settings)
    path = root / "project.md"
    if not path.exists() and not path.is_symlink():
        return "default"
    text = contained_path(root, "project.md").read_text(encoding="utf-8")
    return review_mode(parse_frontmatter(text) if text.startswith("---") else {})


def request_review_findings(
    root: Path, request: dict[str, Any], review: Any, required_rule_ids: list[str],
) -> list[Finding]:
    try:
        mode = project_review_mode(root, context=request.get("context"))
    except (ValueError, TypeError, OSError, UnicodeError, YAMLError) as error:
        return [Finding("review.current_mode", str(error), "project.md")]
    if review is not None:
        return validate_review(review, request.get("request_sha256", ""), required_rule_ids)
    if mode == "strict" or required_rule_ids:
        return [Finding(
            "review.complete_evidence",
            "A completed matching review is required in strict mode or for explicit required rules",
        )]
    return []


def project_mode_snapshot(root: Path) -> tuple[str, str]:
    path = contained_path(root, "project.md")
    content = path.read_bytes()
    text = content.decode("utf-8")
    metadata = parse_frontmatter(text) if text.startswith("---") else {}
    mode = metadata.get("approval_mode", "approve_for_me")
    if mode not in ("approve_for_me", "ask_for_approval"):
        raise ValueError("Invalid project approval mode")
    return mode, hashlib.sha256(content).hexdigest()


def project_mode_findings(
    root: Path, request: dict[str, Any], *, candidate: bool = False
) -> list[Finding]:
    if request["schema_version"] in (2, 3):
        try:
            mode, digest = project_mode_snapshot(root)
        except (ValueError, TypeError, OSError, UnicodeError, YAMLError) as error:
            return [Finding("approval.current_mode", str(error), "project.md")]
    if not candidate:
        try:
            project_review_mode(root, context=request.get("context"))
            path = root / "project.md"
            if request["schema_version"] == 1 and (path.exists() or path.is_symlink()):
                text = contained_path(root, "project.md").read_text(encoding="utf-8")
                metadata = parse_frontmatter(text) if text.startswith("---") else {}
                if "review_mode" in metadata:
                    raise ValueError("Explicit review_mode requires a version-2 generation request")
        except (ValueError, TypeError, OSError, UnicodeError, YAMLError) as error:
            return [Finding("review.current_mode", str(error), "project.md")]
    if request["schema_version"] not in (2, 3):
        return []
    try:
        if request["schema_version"] == 3 and not candidate:
            digest = production_context_module().context_project_sha256(root)
    except (ValueError, TypeError, OSError, UnicodeError, YAMLError) as error:
        return [Finding("approval.current_mode", str(error), "project.md")]
    if request["approval_mode"] != mode or request["project_sha256"] != digest:
        return [
            Finding(
                "approval.current_mode",
                "Project approval mode or project.md changed after request preparation",
                "project.md",
            )
        ]
    return []


def selected_manifest_value(
    metadata: dict[str, Any], evidence: dict[str, Any]
) -> str | None:
    field = evidence.get("field")
    if field not in ("selected_variant", "selected_variants"):
        return None
    selected = metadata.get(field)
    if field == "selected_variants":
        selected = (
            selected.get(evidence.get("key")) if isinstance(selected, dict) else None
        )
    return selected if isinstance(selected, str) and selected != "auto" else None


def approval_matches(root: Path, ref: dict[str, Any], target: Path) -> bool:
    evidence = ref.get("approval_evidence", {})
    try:
        manifest = contained_path(root, evidence.get("manifest", ""))
        metadata = frontmatter(root, evidence.get("manifest", ""))
        selected = selected_manifest_value(metadata, evidence)
        if (
            not isinstance(selected, str)
            or selected == "auto"
            or Path(selected).is_absolute()
            or ".." in Path(selected).parts
        ):
            return False
        return any(
            candidate.resolve() == target
            for candidate in (root / selected, manifest.parent / selected)
        )
    except (OSError, ValueError, TypeError, AttributeError, YAMLError):
        return False


def packet_interval(path: Path, stream_index: int, origin: float) -> tuple[float, float]:
    result = subprocess.run([
        "ffprobe", "-v", "error", "-select_streams", str(stream_index), "-show_packets",
        "-show_entries", "packet=pts_time,duration_time", "-of", "json", str(path),
    ], capture_output=True, text=True, check=True, timeout=20)
    start, end = math.inf, -math.inf
    for packet in json.loads(result.stdout)["packets"]:
        if "pts_time" not in packet:
            continue
        pts = float(packet["pts_time"]) - origin
        duration = float(packet.get("duration_time", 0))
        if math.isfinite(pts) and math.isfinite(duration) and duration >= 0:
            start, end = min(start, pts), max(end, pts + duration)
    return start, end


def observation_intervals(path: Path) -> dict[str, list[tuple[float, float]]]:
    result = subprocess.run([
        "ffprobe", "-v", "error", "-show_entries", "format=start_time,duration:stream=index,codec_type,start_time,duration",
        "-of", "json", str(path),
    ], capture_output=True, text=True, check=True, timeout=20)
    data = json.loads(result.stdout)
    container = data["format"]
    origin = float(container.get("start_time", 0))
    duration = float(container["duration"])
    if not math.isfinite(origin) or not math.isfinite(duration) or duration <= 0:
        raise ValueError("Invalid playback duration")
    intervals: dict[str, list[tuple[float, float]]] = {"picture": [], "sound": []}
    for stream in data["streams"]:
        channel = {"audio": "sound", "video": "picture"}.get(stream["codec_type"])
        if channel is None:
            continue
        if stream.get("duration") not in (None, "N/A") and stream.get("start_time") not in (None, "N/A"):
            start = float(stream["start_time"]) - origin
            end = start + float(stream["duration"])
        else:
            start, end = packet_interval(path, stream["index"], origin)
        if math.isfinite(start) and math.isfinite(end):
            intervals[channel].append((max(0.0, start), min(duration, end)))
    return intervals


def shot_critical_events(root: Path, subject_path: str) -> dict[str, str]:
    subject = Path(subject_path)
    if subject.suffix.lower() not in {".mp4", ".mov", ".webm", ".mkv"}:
        return {}
    manifest = subject.with_name("shot.md")
    if manifest.parts[0] != "scenes" or not ((root / manifest).exists() or (root / manifest).is_symlink()):
        return {}
    try:
        text = contained_path(root, manifest.as_posix()).read_text()
        events = parse_frontmatter(text).get("critical_events", {}) if text.startswith("---") else {}
    except (OSError, ValueError, TypeError, YAMLError) as error:
        raise ValueError("Unreadable shot criteria") from error
    if not isinstance(events, dict) or not all(
        isinstance(name, str) and name.strip() and channel in ("picture", "sound")
        for name, channel in events.items()
    ):
        raise ValueError("critical_events must map each event to picture or sound")
    return events


def legacy_event_findings(root: Path, subject_path: str) -> list[Finding]:
    try:
        if shot_critical_events(root, subject_path):
            return [Finding("approval.passing_review", "Declared shot events require a current review and selection decision")]
    except ValueError as error:
        return [Finding("approval.passing_review", str(error))]
    return []


def critical_event_findings(
    root: Path, subject_path: str, checks: list[dict[str, Any]], method: str
) -> list[Finding]:
    try:
        events = shot_critical_events(root, subject_path)
    except ValueError as error:
        return [Finding("approval.passing_review", str(error))]
    if not events:
        return []
    try:
        intervals = observation_intervals(contained_path(root, subject_path))
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as error:
        return [Finding("approval.passing_review", f"Cannot verify critical-event playback times: {error}")]
    methods = {step.strip().casefold() for step in method.split(",")}
    findings = []
    for name, channel in events.items():
        rows = [row for row in checks if row["criterion"] == name]
        observation = rows[0] if len(rows) == 1 else {}
        timestamp = observation.get("observed_at_s")
        if not (
            observation.get("status") == "pass" and observation.get("perception") == channel
            and (type(timestamp) is int or (type(timestamp) is float and math.isfinite(timestamp)))
            and any(start <= timestamp < end for start, end in intervals[channel])
            and (channel != "sound" or "listening" in methods)
            and observation["evidence"].strip()
        ):
            findings.append(Finding(
                "approval.passing_review", f"Critical event needs one in-range {channel} observation from the recorded inspection: {name}"
            ))
    return findings


def candidate_review_findings(
    root: Path, review: Any, subject_path: str, subject_sha256: str
) -> list[Finding]:
    findings = schema_findings(review, "candidate-review.schema.json")
    if findings:
        return findings
    if (
        review["artifact_path"] != subject_path
        or review["artifact_sha256"] != subject_sha256
        or review["status"] != "pass"
    ):
        findings.append(
            Finding(
                "approval.passing_review", "Review is stale, incomplete, or failing"
            )
        )
    if not any(check["status"] == "pass" for check in review["checks"]):
        findings.append(
            Finding("approval.passing_review", "Review has no passing check")
        )
    if any(check["status"] in ("fail", "incomplete") for check in review["checks"]):
        findings.append(
            Finding(
                "approval.passing_review",
                "Review contains a failed or incomplete check",
            )
        )
    findings.extend(critical_event_findings(root, subject_path, review["checks"], review["inspection_method"]))
    method = review["inspection_method"].lower()
    suffix = Path(subject_path).suffix.lower()
    if suffix in (".mp4", ".mov", ".mkv", ".webm") and not any(
        word in method for word in ("playback", "temporal")
    ):
        findings.append(
            Finding("approval.inspection_method", "Video requires temporal inspection")
        )
    if suffix in (".wav", ".mp3", ".m4a", ".aac", ".flac") and "listen" not in method:
        findings.append(
            Finding("approval.inspection_method", "Audio requires listening evidence")
        )
    try:
        subject = contained_path(root, subject_path)
        if hashlib.sha256(subject.read_bytes()).hexdigest() != subject_sha256:
            findings.append(
                Finding(
                    "approval.selected_hash", "Selected artifact changed", subject_path
                )
            )
    except (ValueError, OSError) as error:
        findings.append(Finding("approval.selected_hash", str(error), subject_path))
    return findings


def studio_project(root: Path, context: Any = None) -> bool:
    try:
        module = production_context_module()
        if module.has_production_manifest(root):
            current = operational_context(root, context=context)
            if current.identity()["kind"] == "production":
                data = json.loads(contained_path(root, "production.json").read_text())
                return any(
                    studio_project(root, module.resolve_context(root, unit["id"]))
                    for unit in data["units"]
                )
            studio = current.studio_root
            initialized = (
                studio.is_dir() and not studio.is_symlink()
                and (studio / "index.html").is_file()
                and (studio / "hyperframes.json").is_file()
            )
            if not initialized:
                return False
            for name in ("index.html", "hyperframes.json"):
                contained_path(root, (studio / name).relative_to(root.resolve()).as_posix())
            return isinstance(json.loads((studio / "hyperframes.json").read_text()), dict)
    except (ValueError, TypeError, OSError, RuntimeError):
        return False
    studio = root / "studio"
    canvas = root / "showcase.json"
    return (
        studio.is_dir()
        and not studio.is_symlink()
        and not canvas.exists()
        and not canvas.is_symlink()
    )


def decision_findings(
    root: Path, decision: Any, *, require_current_project: bool = False,
    context: Any = None, unit_id: str | None = None, production_scope: bool = False,
) -> list[Finding]:
    findings = schema_findings(decision, "production-decision.schema.json")
    if findings:
        return findings
    scope = record_scope_findings(
        root, decision, context=context, unit_id=unit_id,
        production_scope=production_scope, decision=True,
    )
    findings.extend(scope)
    if scope:
        return findings
    effective_context = decision.get("context") if decision["schema_version"] == 2 else None
    if effective_context and not studio_project(root, effective_context):
        findings.append(Finding("approval.authorization", "Scoped decisions require an initialized valid unit Studio"))
    authorization = decision.get("authorization") or {}
    if authorization.get("source") == "chat" and not studio_project(root, effective_context):
        findings.append(
            Finding(
                "approval.authorization",
                "Chat authorization is valid only in a Studio project",
            )
        )
    if decision["result"] != "approved":
        findings.append(Finding("approval.decision_result", "Decision is not approved"))
    subject_sha256 = decision.get("selected_sha256", decision.get("subject_sha256"))
    try:
        subject = contained_path(root, decision["subject_path"])
        if hashlib.sha256(subject.read_bytes()).hexdigest() != subject_sha256:
            findings.append(
                Finding(
                    "approval.selected_hash",
                    "Selected artifact changed",
                    decision["subject_path"],
                )
            )
    except (ValueError, OSError) as error:
        findings.append(
            Finding("approval.selected_hash", str(error), decision["subject_path"])
        )
    try:
        review_path = contained_path(root, decision["review_path"])
        review_bytes = review_path.read_bytes()
        if hashlib.sha256(review_bytes).hexdigest() != decision["review_sha256"]:
            findings.append(
                Finding(
                    "approval.review_hash",
                    "Review file changed",
                    decision["review_path"],
                )
            )
        else:
            review = json.loads(review_bytes)
            findings.extend(
                candidate_review_findings(
                    root, review, decision["subject_path"], subject_sha256
                )
            )
    except (ValueError, OSError, UnicodeError, json.JSONDecodeError) as error:
        findings.append(
            Finding("approval.passing_review", str(error), decision["review_path"])
        )
    for path, digest in decision["upstream_sha256"].items():
        try:
            upstream = contained_path(root, path)
            if hashlib.sha256(upstream.read_bytes()).hexdigest() != digest:
                findings.append(
                    Finding("approval.upstream_hash", "Upstream artifact changed", path)
                )
        except (ValueError, OSError) as error:
            findings.append(Finding("approval.upstream_hash", str(error), path))
    if require_current_project or decision["schema_version"] == 2:
        findings.extend(
            project_mode_findings(
                root,
                {
                    "schema_version": 3 if decision["schema_version"] == 2 else 2,
                    "approval_mode": decision["approval_mode"],
                    "project_sha256": decision["project_sha256"],
                    **({"context": decision["context"]} if decision["schema_version"] == 2 else {}),
                },
            )
        )
    if decision["decision_type"] == "variant_selection":
        findings.extend(profile_selection_findings(root, decision))
    return findings


def approval_decision_findings(
    root: Path, ref: dict[str, Any], target: Path, *, context: Any = None
) -> list[Finding]:
    evidence = ref["approval_evidence"]
    path = ref["path"]
    findings: list[Finding] = []
    if not approval_matches(root, ref, target):
        findings.append(
            Finding(
                "approval.selected_variant",
                "Reference does not match the manifest selection",
                path,
            )
        )
        return findings
    if evidence.get("evidence_type") == "legacy":
        return legacy_event_findings(root, path) + legacy_approval_findings(root, ref)
    try:
        metadata = frontmatter(root, evidence["manifest"])
        if (
            evidence["field"] == "selected_variant"
            and metadata.get("status") != "approved"
        ):
            findings.append(
                Finding(
                    "approval.manifest_status",
                    "Manifest selection is not approved",
                    evidence["manifest"],
                )
            )
        manifest_evidence = metadata.get("selection_evidence")
        if evidence["field"] == "selected_variants":
            manifest_evidence = (
                manifest_evidence.get(evidence["key"])
                if isinstance(manifest_evidence, dict)
                else None
            )
        expected = {
            key: evidence[key]
            for key in (
                "decision_id",
                "decision_path",
                "decision_sha256",
                "review_path",
                "review_sha256",
                "selected_sha256",
            )
        }
        if not isinstance(manifest_evidence, dict) or any(
            manifest_evidence.get(key) != value for key, value in expected.items()
        ):
            findings.append(
                Finding(
                    "approval.manifest_evidence",
                    "Manifest decision evidence differs from request",
                    evidence["manifest"],
                )
            )
        if evidence["decision_path"] != f"decisions/{evidence['decision_id']}.json":
            findings.append(
                Finding(
                    "approval.decision_path",
                    "Decision path does not match decision ID",
                    evidence["decision_path"],
                )
            )
            return findings
        decision_file = contained_path(root, evidence["decision_path"])
        content = decision_file.read_bytes()
        if hashlib.sha256(content).hexdigest() != evidence["decision_sha256"]:
            findings.append(
                Finding(
                    "approval.decision_hash",
                    "Decision file changed",
                    evidence["decision_path"],
                )
            )
            return findings
        decision = json.loads(content)
        decision_context = context
        if (
            isinstance(decision, dict) and isinstance(decision.get("context"), dict)
            and decision["context"].get("kind") == "production"
        ):
            decision_context = production_context_module().resolve_production_context(root)
        findings.extend(decision_findings(root, decision, context=decision_context))
        if schema_findings(decision, "production-decision.schema.json"):
            return findings
        if (
            decision["decision_id"] != evidence["decision_id"]
            or decision["decision_type"] != "variant_selection"
            or decision["subject_path"] != path
            or decision["selected_sha256"] != ref["sha256"]
            or decision["selected_sha256"] != evidence["selected_sha256"]
            or decision["selected_variant"]
            != selected_manifest_value(metadata, evidence)
            or decision["review_path"] != evidence["review_path"]
            or decision["review_sha256"] != evidence["review_sha256"]
            or (
                isinstance(manifest_evidence, dict)
                and (
                    manifest_evidence.get("actor") != decision["actor"]
                    or manifest_evidence.get("approval_mode")
                    != decision["approval_mode"]
                )
            )
        ):
            findings.append(
                Finding(
                    "approval.decision_binding",
                    "Decision does not match the selected reference",
                    path,
                )
            )
    except (
        ValueError,
        TypeError,
        OSError,
        UnicodeError,
        json.JSONDecodeError,
        YAMLError,
    ) as error:
        findings.append(Finding("approval.decision_binding", str(error), path))
    return findings


def legacy_approval_findings(root: Path, ref: dict[str, Any]) -> list[Finding]:
    evidence = ref["approval_evidence"]
    findings: list[Finding] = []
    if evidence["selected_sha256"] != ref["sha256"]:
        findings.append(
            Finding(
                "approval.selected_hash",
                "Legacy selection hash differs from reference",
                ref["path"],
            )
        )
    try:
        metadata = frontmatter(root, evidence["manifest"])
        if (
            evidence["field"] == "selected_variant"
            and metadata.get("status") != "approved"
        ):
            findings.append(
                Finding(
                    "approval.legacy_status",
                    "Legacy selection is not approved",
                    evidence["manifest"],
                )
            )
        selected = selected_manifest_value(metadata, evidence)
        audit_path = contained_path(root, evidence["audit_path"])
        audit_bytes = audit_path.read_bytes()
        if hashlib.sha256(audit_bytes).hexdigest() != evidence["audit_sha256"]:
            findings.append(
                Finding(
                    "approval.legacy_audit",
                    "Legacy audit log changed",
                    evidence["audit_path"],
                )
            )
        else:
            latest = None
            for line in audit_bytes.decode("utf-8").splitlines():
                event = json.loads(line)
                selections = event.get("selections", {})
                if (
                    isinstance(selections, dict)
                    and evidence["legacy_asset_id"] in selections
                ):
                    latest = selections[evidence["legacy_asset_id"]]
            if latest != selected:
                findings.append(
                    Finding(
                        "approval.legacy_audit",
                        "Legacy audit does not confirm the current selection",
                        evidence["audit_path"],
                    )
                )
    except (
        ValueError,
        TypeError,
        OSError,
        UnicodeError,
        json.JSONDecodeError,
        YAMLError,
    ) as error:
        findings.append(
            Finding("approval.legacy_audit", str(error), evidence["audit_path"])
        )
    return findings


def board_finding(path: str) -> Finding:
    return Finding(
        "board.animatic_review_only",
        "Storyboard panels, boards, sheets, overviews and animatics are planning artifacts, never generation inputs",
        path,
    )


def is_draft_promotion(params: Any) -> bool:
    task_id = params.get("draft_task_id") if isinstance(params, dict) else None
    return isinstance(task_id, str) and bool(task_id.strip())


def selected_profile_source(root: Path, task: dict[str, Any]) -> Path:
    source = contained_path(root, f"requests/request_{task['asset_id']}.json")
    recorded = json.loads(source.read_text())
    findings = request_hash_findings(root, recorded)
    if findings:
        raise ValueError("; ".join(finding.message for finding in findings))
    registry = json.loads(contained_path(root, "task_ids.json").read_text())
    if schema_findings(registry, "task-registry.schema.json"):
        raise ValueError("Selected request requires a valid registry")
    matches = [
        registered for registered in registry["tasks"]
        if registered["operation_id"] == task["operation_id"]
    ]
    if len(matches) != 1 or matches[0] != task:
        raise ValueError("Selected request requires its exact unique registered operation")
    mutable = {"submission_status", "provider_task_id", "provider_status", "review_status", "cost"}
    if (
        {key: value for key, value in recorded.items() if key not in mutable}
        != {key: value for key, value in task.items() if key not in mutable}
    ):
        raise ValueError("Selected receipt differs from the registered request identity")
    return source


def profile_selection_findings(root: Path, decision: dict[str, Any]) -> list[Finding]:
    path = root / "task_ids.json"
    if not path.exists() and not path.is_symlink():
        return []
    try:
        registry = json.loads(contained_path(root, "task_ids.json").read_text())
        if schema_findings(registry, "task-registry.schema.json"):
            raise ValueError("Cannot verify selected source against an invalid registry")
        subject = (root / decision["subject_path"]).resolve()
        for task in registry["tasks"]:
            output = task.get("extensions", {}).get("expected_output")
            if (
                execution_profile(task) is None or not isinstance(output, str)
                or (root / output).resolve() != subject
            ):
                continue
            source = selected_profile_source(root, task)
            relative = source.relative_to(root.resolve()).as_posix()
            if decision["upstream_sha256"].get(relative) != hashlib.sha256(source.read_bytes()).hexdigest():
                raise ValueError("Profile selection requires the exact registered source receipt hash")
    except (ValueError, KeyError, TypeError, OSError, UnicodeError) as error:
        return [Finding("approval.upstream_hash", str(error), "task_ids.json")]
    return []


def draft_selected(
    root: Path, draft: dict[str, Any], *, require_decision: bool = False
) -> bool:
    scoped = draft.get("schema_version") == 3
    if scoped and record_scope_findings(root, draft, context=draft.get("context")):
        return False
    profile_request = None
    if execution_profile(draft) is not None:
        try:
            profile_request = selected_profile_source(root, draft)
        except (ValueError, KeyError, TypeError, OSError, UnicodeError):
            return False
    output = draft.get("extensions", {}).get("expected_output")
    if draft["review_status"] == "approved" and not require_decision and not scoped and profile_request is None:
        project = root / "project.md"
        project_text = (
            contained_path(root, "project.md").read_text()
            if project.exists() or project.is_symlink()
            else ""
        )
        metadata = parse_frontmatter(project_text) if project_text.startswith("---") else {}
        shot_output = output if output is not None else Path(draft["prompt_file"]).with_suffix(".mp4").as_posix()
        if "approval_mode" not in metadata and not legacy_event_findings(root, shot_output):
            return True
    for path in sorted((root / "decisions").glob("*.json")):
        try:
            decision = json.loads(
                contained_path(root, f"decisions/{path.name}").read_text()
            )
        except (ValueError, OSError, UnicodeError):
            continue
        if (
            isinstance(decision, dict)
            and decision.get("decision_type") == "variant_selection"
            and decision.get("subject_path") == output
            and (
                profile_request is None or (
                    isinstance(decision.get("upstream_sha256"), dict)
                    and decision["upstream_sha256"].get(profile_request.relative_to(root.resolve()).as_posix())
                    == hashlib.sha256(profile_request.read_bytes()).hexdigest()
                )
            )
            and not decision_findings(
                root, decision, require_current_project=True, context=draft.get("context"),
            )
        ):
            return True
    return False


def ordinary_source(root: Path, operation_id: str) -> dict[str, Any]:
    registry = json.loads(contained_path(root, "task_ids.json").read_text())
    if schema_findings(registry, "task-registry.schema.json"):
        raise ValueError("Invalid ordinary-preview registry")
    sources = [task for task in registry["tasks"] if task["operation_id"] == operation_id]
    if len(sources) != 1:
        raise ValueError("Ordinary final requires one registered preview operation")
    source: dict[str, Any] = sources[0]
    if not source["provider_task_id"] or sum(
        task["provider_task_id"] == source["provider_task_id"] for task in registry["tasks"]
    ) != 1:
        raise ValueError("Ordinary preview must have one unique provider task ID")
    return source


def ordinary_final_findings(root: Path, request: dict[str, Any]) -> list[Finding]:
    lineage = request.get("extensions", {}).get("ordinary_final")
    if lineage is None:
        return []
    try:
        source = ordinary_source(root, lineage["source_operation_id"])
        output = source.get("extensions", {}).get("expected_output")
        final_output = request["extensions"].get("expected_output")
        if (
            source["submission_status"] != "terminal" or source["provider_status"] != "succeeded"
            or source["review_status"] == "rejected"
            or source.get("extensions", {}).get("execution_stage") != "ordinary_preview"
            or source["request_sha256"] != lineage["source_request_sha256"]
            or execution_profile(source) != execution_profile(request)
            or native_draft_findings(source)
            or any(source.get(key) != request.get(key) for key in (
                "model", "operation", "transport", "context", "prompt_sha256", "references",
                "schema_version", "approval_mode", "project_sha256",
            ))
        ):
            raise ValueError("Final requires a successful preview with the same scope, profile and creative inputs")
        if (
            source["operation_id"] == request["operation_id"] or source["asset_id"] == request["asset_id"]
            or not isinstance(final_output, str) or not final_output.strip()
            or Path(final_output).is_absolute() or ".." in Path(final_output).parts
            or not (root / final_output).resolve().is_relative_to(root.resolve())
            or contained_path(root, output) == (root / final_output).resolve()
        ):
            raise ValueError("Ordinary final requires a new operation, asset and output path")
        output_controls = {"resolution", "watermark", "return_last_frame", "priority", "execution_expires_after"}
        creative = [
            json.dumps({key: value for key, value in item["params"].items() if key not in output_controls}, sort_keys=True)
            for item in (source, request)
        ]
        if creative[0] != creative[1]:
            raise ValueError("Ordinary final cannot change creative parameters")
        decision_bytes = contained_path(root, lineage["decision_path"]).read_bytes()
        decision = json.loads(decision_bytes)
        if (
            hashlib.sha256(decision_bytes).hexdigest() != lineage["decision_sha256"]
            or decision_findings(root, decision, require_current_project=True, context=request.get("context"))
            or decision["decision_type"] != "variant_selection"
            or lineage["decision_path"] != f"decisions/{decision['decision_id']}.json"
            or decision["subject_path"] != output
            or decision.get("context") != request.get("context")
        ):
            raise ValueError("Ordinary final requires a current, selected preview and its bound decision")
    except (KeyError, ValueError, TypeError, OSError, UnicodeError, YAMLError) as error:
        return [Finding("model.execution_profile", str(error), "task_ids.json")]
    return []


def draft_promotion_findings(root: Path, request: dict[str, Any]) -> list[Finding]:
    if execution_profile(request) is not None:
        findings = native_draft_findings(request)
        if findings:
            return findings
    task_id = request["params"]["draft_task_id"]
    try:
        registry = json.loads(contained_path(root, "task_ids.json").read_text())
        if schema_findings(registry, "task-registry.schema.json"):
            raise ValueError("Task registry is invalid")
        matches = [task for task in registry["tasks"] if task["provider_task_id"] == task_id]
        if len(matches) > 1:
            raise ValueError("Provider draft task identity is not unique")
        draft = matches[0] if matches else None
        if draft is None:
            message = f"draft_task_id {task_id} names no registered operation"
        elif draft.get("context") != request.get("context"):
            message = "Draft and promotion must have the same effective production context"
        elif request.get("schema_version") == 3 and (
            record_scope_findings(root, request, context=request.get("context"))
            or record_scope_findings(root, draft, context=request.get("context"))
        ):
            message = "Draft production context is stale or invalid"
        elif not (
            native_task_supported(draft)
            and draft["model"] == request["model"]
            and draft["operation"] == request["operation"]
        ):
            message = f"{draft['operation_id']} is not a verified native draft of this model"
        elif (
            draft["submission_status"] != "terminal"
            or draft["provider_status"] != "succeeded"
        ):
            message = f"{draft['operation_id']} is not a successfully completed draft"
        elif not draft_selected(
            root,
            draft,
            require_decision=request["schema_version"] in (2, 3) or draft["schema_version"] in (2, 3),
        ):
            message = f"{draft['operation_id']} has no approved review or selection"
        elif draft["prompt_sha256"] != request["prompt_sha256"]:
            message = f"Prompt differs from the prompt of {draft['operation_id']}"
        elif draft["transport"] != request["transport"]:
            message = "Native promotion must use the draft transport"
        elif execution_profile(draft) != execution_profile(request):
            message = "Native promotion must preserve the exact hash-bound execution profile"
        elif (draft["schema_version"] == 3 or execution_profile(draft) is not None) and (
            request_hash_findings(root, draft)
            or reference_findings(
                root, draft["references"], contained_path(root, draft["prompt_file"]).read_text(),
                draft["schema_version"], model=draft["model"], context=draft.get("context"),
            )
        ):
            message = "Native draft creative or reference evidence is stale"
        elif request["references"] and [
            {key: ref.get(key) for key in ("sha256", "role", "binding")} for ref in request["references"]
        ] != [
            {key: ref.get(key) for key in ("sha256", "role", "binding")} for ref in draft["references"]
        ]:
            message = "Promotion must inherit or preserve all ordered reference hashes"
        elif any(
            value != draft["params"].get(key)
            for key, value in request["params"].items()
            if key not in (
                "draft_task_id", "resolution", "draft", "watermark",
                "return_last_frame", "expiry", "priority",
                "execution_expires_after", "safety_identifier",
            )
        ):
            message = "Promotion must not change native draft creative parameters"
        else:
            if request["schema_version"] == 3 or execution_profile(request) is not None or (root / "drafts.json").exists():
                ledger = importlib.import_module("draft_ledger")
                ledger.require_promotable_draft(root, draft, request["operation_id"])
            return []
    except (ValueError, TypeError, OSError, UnicodeError, YAMLError) as error:
        message = f"Cannot verify the draft: {error}"
    return [Finding("seedance.draft_promotion_source", message, "task_ids.json")]


def reference_findings(
    root: Path,
    references: list[dict[str, Any]],
    prompt: str,
    schema_version: int = 1,
    *,
    model: str = "",
    allow_board_references: bool = False,
    inherits_inputs: bool = False,
    context: Any = None,
) -> list[Finding]:
    findings: list[Finding] = []
    guard_boards = board_guard_applies(model, allow_board_references)
    counters = {"Image": 0, "Video": 0, "Audio": 0}
    expected_bindings: list[str] = []
    for ref in references:
        path = ref["path"]
        board_flagged = guard_boards and is_board_artifact(path)
        if ref.get("control_only"):
            findings.append(
                Finding(
                    "references.control_only",
                    "Control-only assets are not eligible generation inputs",
                    path,
                )
            )
        try:
            target = contained_path(root, path)
        except ValueError as error:
            if board_flagged:
                findings.append(board_finding(path))
            findings.append(Finding("path.containment", str(error), path))
            continue
        if not board_flagged and guard_boards:
            board_flagged = is_board_artifact(
                target.relative_to(root.resolve()).as_posix()
            )
        if board_flagged:
            findings.append(board_finding(path))
        if hashlib.sha256(target.read_bytes()).hexdigest() != ref["sha256"]:
            findings.append(
                Finding("references.current_hashes", "Reference content changed", path)
            )
        if schema_version in (2, 3):
            if schema_version == 3 and ref["approval_evidence"].get("evidence_type") == "legacy":
                findings.append(Finding("production.context_hash", "Unscoped reference approval cannot authorize scoped work", path))
            else:
                findings.extend(approval_decision_findings(root, ref, target, context=context))
        else:
            findings.extend(legacy_event_findings(root, path))
            if not approval_matches(root, ref, target):
                findings.append(Finding(
                    "approval.explicit_choice", "Reference must match an explicit manifest selection", path,
                ))
        media = (
            "Audio"
            if "audio" in ref["role"]
            else "Video"
            if "video" in ref["role"]
            else "Image"
        )
        counters[media] += 1
        expected = f"@{media} {counters[media]}"
        expected_bindings.append(ref["binding"])
        if ref["binding"] != expected or expected not in prompt:
            findings.append(
                Finding(
                    "references.ordered_bindings",
                    f"Expected bound input {expected}",
                    path,
                )
            )
    actual = set(re.findall(r"@(?:Image|Video|Audio) \d+\b", prompt))
    if inherits_inputs and not references:
        return findings
    if actual != set(expected_bindings):
        findings.append(
            Finding(
                "references.ordered_bindings",
                "Prompt bindings and ordered inputs differ",
            )
        )
    return findings


def capability_schema_findings(schema: dict[str, Any]) -> list[Finding]:
    visited = 0
    active: set[int] = set()
    mapping_keywords = (
        "properties", "patternProperties", "$defs", "definitions", "dependentSchemas",
    )
    single_keywords = (
        "additionalProperties", "unevaluatedProperties", "propertyNames", "items",
        "contains", "unevaluatedItems", "not", "if", "then", "else",
    )
    array_keywords = ("allOf", "anyOf", "oneOf", "prefixItems")

    def resolve(reference: Any) -> Any:
        if not isinstance(reference, str) or not reference.startswith("#"):
            raise ValueError("Capability schemas must be self-contained; remote references are not loaded")
        pointer = unquote(reference[1:])
        if not pointer:
            return schema
        if not pointer.startswith("/"):
            raise ValueError("Unsupported local capability reference; expected a JSON pointer")
        target: Any = schema
        for encoded in pointer[1:].split("/"):
            if re.search(r"~(?![01])", encoded):
                raise ValueError("Invalid escaped local capability pointer")
            segment = encoded.replace("~1", "/").replace("~0", "~")
            if isinstance(target, dict) and segment in target:
                target = target[segment]
            elif isinstance(target, list) and re.fullmatch(r"0|[1-9][0-9]*", segment):
                index = int(segment)
                if index >= len(target):
                    raise ValueError("Dangling local capability reference")
                target = target[index]
            else:
                raise ValueError("Dangling local capability reference")
        return target

    def visit(value: Any, depth: int) -> None:
        nonlocal visited
        visited += 1
        if depth > 64:
            raise ValueError("Capability schema depth budget exceeded (64)")
        if visited > 4096:
            raise ValueError("Capability schema node budget exceeded (4096)")
        if isinstance(value, bool):
            return
        if not isinstance(value, dict):
            raise TypeError("Invalid capability schema target; expected an object or boolean")
        identity = id(value)
        if identity in active:
            raise ValueError("Recursive local capability schema cannot be evaluated safely")
        active.add(identity)
        try:
            for keyword in ("$ref", "$dynamicRef"):
                if keyword in value:
                    visit(resolve(value[keyword]), depth + 1)
            for keyword in mapping_keywords:
                children = value.get(keyword, {})
                if not isinstance(children, dict):
                    raise TypeError(f"Invalid capability schema mapping: {keyword}")
                for child in children.values():
                    visit(child, depth + 1)
            for keyword in single_keywords:
                if keyword in value:
                    visit(value[keyword], depth + 1)
            for keyword in array_keywords:
                children = value.get(keyword, [])
                if not isinstance(children, list):
                    raise TypeError(f"Invalid capability schema array: {keyword}")
                for child in children:
                    visit(child, depth + 1)
        finally:
            active.remove(identity)

    try:
        visit(schema, 0)
    except (ValueError, TypeError, RecursionError) as error:
        return [Finding("model.supported_mode", str(error))]
    return []


def execution_profile(request: dict[str, Any]) -> Any:
    return request.get("extensions", {}).get("execution_profile")


def profile_binding_findings(
    request: dict[str, Any], evidence: dict[str, Any], *, historical: bool = False,
) -> list[Finding]:
    binding = execution_profile(request)
    if not isinstance(binding, dict) or not {"destination", "evidence"}.issubset(binding) or set(binding) - {"destination", "evidence", "reference_durations"}:
        return [Finding("model.execution_profile", "Version 2 requires an independently intended destination and persisted evidence")]
    destination = binding["destination"]
    if not isinstance(destination, dict) or set(destination) != set(DESTINATION_FIELDS):
        return [Finding("model.execution_profile", "Destination requires provider, model, operation, transport and tool-schema revision")]
    if any(not isinstance(destination[key], str) or not destination[key].strip() for key in DESTINATION_FIELDS):
        return [Finding("model.execution_profile", "Destination fields must be nonempty strings")]
    findings = []
    if binding["evidence"] != evidence:
        findings.append(Finding("model.execution_profile", "Capability evidence differs from the hash-bound snapshot"))
    if any(evidence.get(key) != destination[key] for key in DESTINATION_FIELDS) or any(
        request.get(key) != destination[key] for key in ("model", "operation", "transport")
    ):
        findings.append(Finding("model.execution_profile", "Evidence does not match the independently intended destination"))
    if evidence["operations"] != [evidence["operation"]]:
        findings.append(Finding("model.execution_profile", "A version 2 profile covers exactly one operation"))
    try:
        start = datetime.fromisoformat(evidence["valid_from"])
        end = datetime.fromisoformat(evidence["expires_at"])
        verified = datetime.fromisoformat(evidence["verified_at"])
        if not start <= verified < end or verified > datetime.now(UTC) or (
            not historical and datetime.now(UTC) >= end
        ):
            raise ValueError("Profile evidence is expired, future-dated or has an invalid validity interval")
    except (ValueError, TypeError) as error:
        findings.append(Finding("model.execution_profile", str(error)))
    return findings


def needs_video_profile(model: str) -> bool:
    # Names can trigger stricter validation. Only exact bindings grant legacy behavior.
    return "seedance" in model.lower() and model not in NATIVE_DRAFT_MODELS | LEGACY_20_MODELS


def native_lifetime_days(task: dict[str, Any]) -> int | None:
    """Read a validated native binding. Legacy ledgers retain date-based seven-day expiry."""
    if task.get("extensions", {}).get("execution_stage") is None or task.get("model") in NATIVE_DRAFT_MODELS:
        return 7
    evidence = execution_profile(task)["evidence"]
    if evidence["preview"]["promotion"] != "supported":
        return None
    controls = evidence["native_controls"]
    if controls.get("timestamp_basis") != "acknowledgment_utc_date" or type(controls.get("lifetime_days")) is not int:
        raise ValueError("Promotion needs a verified lifetime and supported timestamp basis")
    days = int(controls["lifetime_days"])
    if days < 1 or days > (date.max - datetime.now(UTC).date()).days:
        raise ValueError("Invalid promotion lifetime")
    return days


def video_stage_findings(
    request: dict[str, Any], evidence: dict[str, Any], *, historical: bool = False,
) -> list[Finding]:
    from seedance_constraints import constraint_error

    extensions = request.get("extensions", {})
    stage = extensions.get("execution_stage")
    params, preview = request["params"], evidence["preview"]
    native = preview["native_draft"] == "supported"
    promotion = preview["promotion"] == "supported"
    if not historical:
        error = constraint_error(
            request["model"], request["operation"], params, evidence, native=native, promotion=promotion,
        )
        if error:
            return [Finding("model.supported_mode", error)]
    if stage not in EXECUTION_STAGES or evidence.get("support") != "verified":
        return [Finding("model.execution_profile", "Specify a verified Seedance operation and execution stage")]
    if (stage == "ordinary_final") != ("ordinary_final" in extensions):
        return [Finding("model.execution_profile", "Only an ordinary final requires its selected preview")]
    controls = evidence.get("native_controls", {})
    if (promotion and not native) or (controls and not native):
        return [Finding("seedance.native_draft", "Contradictory native controls or promotion evidence")]
    if stage in ("native_draft", "promotion"):
        if not native or not controls.get("draft_resolutions"):
            return [Finding("seedance.native_draft", "Native Draft needs verified support and resolutions")]
        if promotion:
            try:
                native_lifetime_days(request)
            except ValueError as error:
                return [Finding("seedance.native_draft", str(error))]
            if not controls.get("final_resolutions"):
                return [Finding("seedance.native_draft", "Promotion needs verified final resolutions")]
        if stage == "native_draft":
            if (
                params.get("draft") is not True or "draft_task_id" in params
                or params.get("resolution") not in controls["draft_resolutions"]
            ):
                return [Finding("seedance.native_draft", "Native Draft requires true and a verified Draft resolution")]
        elif (
            not promotion or "draft" in params or not is_draft_promotion(params)
            or params.get("resolution") not in controls["final_resolutions"]
        ):
            return [Finding("seedance.native_draft", "Promotion needs a verified target and one native task ID")]
    elif "draft" in params or "draft_task_id" in params:
        return [Finding("seedance.native_draft", "Ordinary generation must omit both Draft controls")]
    elif stage == "direct_final":
        if evidence.get("workspace_policy", {}).get("preview_required") is not False:
            return [Finding("model.execution_profile", "A direct final needs explicit permission to skip preview")]
    elif preview["ordinary_preview"] != "supported":
        return [Finding("model.execution_profile", "Ordinary preview support must be verified")]
    return []


def native_draft_findings(
    request: dict[str, Any], evidence: Any = None, *, historical: bool = False,
) -> list[Finding]:
    params = request.get("params", {})
    promotion = is_draft_promotion(params)
    draft = params.get("draft") is True
    model = request.get("model", "")
    mandatory = model in NATIVE_DRAFT_MODELS
    binding = execution_profile(request)
    extensions = request.get("extensions", {})
    stage = extensions.get("execution_stage")
    if not historical and needs_video_profile(model) and binding is None:
        return [Finding("model.execution_profile", "Fresh Seedance work requires a bound version 2 profile")]
    if stage is not None and not needs_video_profile(model) and (
        not mandatory or stage != ("promotion" if promotion else "native_draft")
    ):
        return [Finding("model.execution_profile", "Execution stage does not match the selected model")]
    if "ordinary_final" in extensions and stage != "ordinary_final":
        return [Finding("model.execution_profile", "Ordinary lineage belongs only to an ordinary final")]
    if binding is not None:
        if not isinstance(binding, dict):
            return [Finding("model.execution_profile", "Invalid persisted execution profile")]
        evidence = binding.get("evidence") if evidence is None else evidence
        findings = capability_findings(request, evidence, historical=historical)
        if findings:
            return findings
        if evidence.get("schema_version") != 2:
            return [Finding("model.execution_profile", "Persisted execution profiles require version 2 evidence")]
        preview = evidence["preview"]
        if needs_video_profile(model) and (not historical or stage is not None):
            return video_stage_findings(request, evidence, historical=historical)
        if not historical and "support" in evidence and evidence["support"] != "verified":
            return [Finding("model.supported_mode", "The selected operation is not verified")]
    else:
        preview = {
            "native_draft": "supported" if mandatory and request.get("transport") == "ark-mcp" else "unknown",
            "promotion": "supported" if mandatory and request.get("transport") == "ark-mcp" else "unknown",
            "ordinary_preview": "unknown",
        }
    message = None
    if mandatory and not (draft or promotion):
        message = "Exact standard 2.5 and Premium policy requires native 480p Draft before final promotion"
    elif promotion and (draft or preview["promotion"] != "supported" or preview["native_draft"] != "supported"):
        message = "Promotion requires verified native Draft and promotion mechanics, never an ordinary preview"
    elif draft and (params.get("resolution") != "480p" or preview["native_draft"] != "supported"):
        message = "Native Draft requires boolean draft=true, explicit 480p and verified native mechanics"
    elif binding is not None and not (draft or promotion) and params.get("resolution") == "480p" and preview["ordinary_preview"] != "supported":
        message = "Ordinary preview support is unknown or unsupported; do not drop draft as fallback"
    elif "draft" in params and not isinstance(params["draft"], bool):
        message = "Draft control must be a boolean"
    return [Finding("seedance.native_draft", message)] if message else []


def native_task_supported(task: dict[str, Any]) -> bool:
    return (
        task.get("params", {}).get("draft") is True
        and not native_draft_findings(task)
    )


def native_task_identity_supported(task: dict[str, Any]) -> bool:
    if schema_findings(task, "generation-request.schema.json"):
        return False
    return (
        task["submission_status"] in ("acknowledged", "terminal")
        and isinstance(task["provider_task_id"], str)
        and bool(task["provider_task_id"].strip())
        and task["params"].get("draft") is True
        and not native_draft_findings(task, historical=True)
    )


def capability_findings(
    request: dict[str, Any], evidence: Any, *, historical: bool = False,
) -> list[Finding]:
    malformed = schema_findings(evidence, "capability-evidence.schema.json")
    if malformed:
        return [
            Finding("model.supported_mode", finding.message) for finding in malformed
        ]
    findings: list[Finding] = []
    if evidence.get("schema_version") == 2:
        findings.extend(profile_binding_findings(request, evidence, historical=historical))
    elif execution_profile(request) is not None:
        findings.append(Finding("model.execution_profile", "A persisted profile cannot use legacy capability evidence"))
    if evidence.get("model") != request["model"] or request[
        "operation"
    ] not in evidence.get("operations", []):
        findings.append(
            Finding(
                "model.supported_mode",
                "Model or operation is absent from capability evidence",
            )
        )
    properties = evidence.get("parameters", {})
    if not isinstance(properties, dict):
        return [
            Finding(
                "model.supported_mode", "Parameter evidence must be a schema mapping"
            )
        ]
    schema = {
        "type": "object",
        "properties": properties,
        "additionalProperties": False,
        "required": evidence.get("required_parameters", []),
    }
    if evidence.get("parameter_constraints"):
        schema["allOf"] = evidence["parameter_constraints"]
    schema_failures = capability_schema_findings(schema)
    if schema_failures:
        return findings + schema_failures
    try:
        Draft202012Validator.check_schema(schema)
        for error in Draft202012Validator(schema, registry=Registry()).iter_errors(request["params"]):
            findings.append(Finding("model.supported_mode", error.message))
    except (SchemaError, TypeError, ValueError, RecursionError, Unresolvable) as error:
        findings.append(
            Finding("model.supported_mode", f"Invalid capability schema: {error}")
        )
    roles = [ref["role"] for ref in request["references"]]
    if any(role not in evidence.get("reference_roles", []) for role in roles):
        findings.append(
            Finding("model.supported_mode", "Reference role is unsupported")
        )
    maximum = evidence.get("max_references", 0)
    if not isinstance(maximum, int) or len(roles) > maximum:
        findings.append(
            Finding(
                "model.supported_mode", "Reference count exceeds verified allowance"
            )
        )
    if evidence.get("schema_version") == 2:
        modalities = {
            "first_frame": "image", "last_frame": "image", "reference_image": "image",
            "reference_video": "video", "reference_audio": "audio",
        }
        for modality in ("image", "video", "audio"):
            refs = [ref for ref in request["references"] if modalities.get(ref["role"]) == modality]
            limits = evidence["modality_limits"].get(modality)
            if refs and (limits is None or len(refs) > limits["max_count"]):
                findings.append(Finding("model.supported_mode", f"{modality} count exceeds verified modality allowance"))
            if refs and limits is not None and "max_duration_seconds" in limits:
                binding = execution_profile(request)
                measured = binding.get("reference_durations", {}) if isinstance(binding, dict) else {}
                durations = [
                    measured.get(ref.get("sha256"), ref.get("duration_seconds"))
                    if isinstance(measured, dict) else None for ref in refs
                ]
                if any(
                    isinstance(value, bool) or not isinstance(value, int | float)
                    or not math.isfinite(value)
                    or not 0 < value <= limits["max_duration_seconds"]
                    for value in durations
                ) or sum(value for value in durations if isinstance(value, int | float)) > limits["max_duration_seconds"]:
                    findings.append(Finding("model.supported_mode", f"{modality} duration is missing, invalid or exceeds verified total"))
    if (
        "reference_image" in roles
        and any(role in roles for role in ("first_frame", "last_frame"))
        and not evidence.get("supports_first_frame_with_reference_images", False)
    ):
        findings.append(
            Finding(
                "model.supported_mode",
                "Mixed frame and reference-image roles are not verified",
            )
        )
    return findings


def request_hash_findings(project_root: Path, request: Any) -> list[Finding]:
    findings = schema_findings(request, "generation-request.schema.json")
    if findings:
        return findings
    root = Path(project_root).resolve()
    try:
        prompt_path = contained_path(root, request["prompt_file"])
        prompt_bytes = prompt_path.read_bytes()
        prompt_bytes.decode("utf-8")
    except (ValueError, OSError, UnicodeError) as error:
        return [Finding("path.containment", str(error), request["prompt_file"])]
    if hashlib.sha256(prompt_bytes).hexdigest() != request["prompt_sha256"]:
        findings.append(
            Finding(
                "prompt.current_hash",
                "Prompt snapshot content changed",
                request["prompt_file"],
            )
        )
    try:
        digest = compute_request_hash(
            prompt_bytes,
            request["references"],
            request["model"],
            request["operation"],
            request["params"],
            approval_mode=request.get("approval_mode"),
            project_sha256=request.get("project_sha256"),
            schema_version=request["schema_version"],
            context=request.get("context"),
            execution_profile=execution_profile(request),
            execution_stage=request.get("extensions", {}).get("execution_stage"),
            ordinary_final=request.get("extensions", {}).get("ordinary_final"),
        )
        if digest != request["request_sha256"]:
            findings.append(
                Finding(
                    "request.current_hash",
                    "Request content differs from the reviewed request",
                )
            )
    except (ValueError, TypeError) as error:
        findings.append(Finding("request.current_hash", str(error)))
    return findings


def candidate_request_findings(
    project_root: Path, request: Any, *, manifest: str | Path, unit_id: str | None = None
) -> list[Finding]:
    findings = request_hash_findings(project_root, request)
    if schema_findings(request, "generation-request.schema.json"):
        return findings
    findings.extend(native_draft_findings(request))
    if request["schema_version"] != 3:
        return findings + [Finding("production.context_hash", "Candidate request must be version 3")]
    findings.extend(candidate_scope_findings(
        project_root, request["context"], manifest=manifest, unit_id=unit_id,
    ))
    findings.extend(project_mode_findings(project_root, request, candidate=True))
    return findings


def prepared_evidence_findings(
    project_root: Path, request: Any, allow_board_references: bool = False, *,
    unit_id: str | None = None, production_scope: bool = False, context: Any = None,
) -> list[Finding]:
    return _request_evidence_findings(
        project_root, request, allow_board_references, unit_id=unit_id,
        production_scope=production_scope, context=context,
    )


def adoption_evidence_findings(
    project_root: Path, request: Any, *,
    unit_id: str | None = None, production_scope: bool = False, context: Any = None,
) -> list[Finding]:
    return _request_evidence_findings(
        project_root, request, True, unit_id=unit_id,
        production_scope=production_scope, context=context, existing_submission=True,
    )


def _request_evidence_findings(
    project_root: Path, request: Any, allow_board_references: bool, *,
    unit_id: str | None = None, production_scope: bool = False, context: Any = None,
    existing_submission: bool = False,
) -> list[Finding]:
    root = Path(project_root).resolve()
    findings = request_hash_findings(root, request)
    if schema_findings(request, "generation-request.schema.json"):
        return findings
    if not existing_submission:
        findings.extend(native_draft_findings(request))
        if not findings:
            findings.extend(ordinary_final_findings(root, request))
    scope = record_scope_findings(
        root, request, context=context, unit_id=unit_id, production_scope=production_scope,
    )
    if scope:
        return findings + scope
    try:
        prompt_bytes = contained_path(root, request["prompt_file"]).read_bytes()
        prompt_text = prompt_bytes.decode("utf-8")
    except (ValueError, OSError, UnicodeError) as error:
        return findings + [Finding("path.containment", str(error), request["prompt_file"])]
    if (
        hashlib.sha256(prompt_bytes).hexdigest() != request["prompt_sha256"]
        and not any(finding.rule_id == "prompt.current_hash" for finding in findings)
    ):
        findings.append(Finding(
            "prompt.current_hash", "Prompt snapshot content changed", request["prompt_file"],
        ))
    promotion = is_draft_promotion(request["params"])
    promotion_findings = draft_promotion_findings(root, request) if promotion else []
    findings.extend(
        reference_findings(
            root,
            request["references"],
            prompt_text,
            request["schema_version"],
            model=request["model"],
            allow_board_references=allow_board_references,
            inherits_inputs=promotion and not promotion_findings,
            context=request.get("context"),
        )
    )
    findings.extend(promotion_findings)
    findings.extend(project_mode_findings(root, request))
    if (
        request["submission_status"] != "prepared"
        or request["provider_task_id"] is not None
    ):
        findings.append(
            Finding(
                "submission.reconcile_unknown",
                "Existing or uncertain operations must reconcile rather than submit",
            )
        )
    return findings


def validate_request(
    project_root: Path,
    request: Any,
    capability_evidence: Any,
    allow_board_references: bool = False,
    *, unit_id: str | None = None, production_scope: bool = False, context: Any = None,
) -> list[Finding]:
    findings = prepared_evidence_findings(
        project_root, request, allow_board_references, unit_id=unit_id,
        production_scope=production_scope, context=context,
    )
    if schema_findings(request, "generation-request.schema.json"):
        return findings
    findings.extend(capability_findings(request, capability_evidence))
    return findings


def validate_adoption_request(
    project_root: Path, request: Any, capability_evidence: Any, *,
    unit_id: str | None = None, production_scope: bool = False, context: Any = None,
) -> list[Finding]:
    findings = adoption_evidence_findings(
        project_root, request, unit_id=unit_id,
        production_scope=production_scope, context=context,
    )
    if schema_findings(request, "generation-request.schema.json"):
        return findings
    findings.extend(capability_findings(request, capability_evidence, historical=True))
    return findings


def validate_review(
    review: Any, request_hash: str, required_rule_ids: list[str]
) -> list[Finding]:
    findings = schema_findings(review, "review-result.schema.json")
    if findings:
        return findings
    if (
        review["request_sha256"] != request_hash
        or review["reviewer_status"] != "complete"
    ):
        findings.append(
            Finding(
                "review.complete_evidence",
                "Review is incomplete or belongs to another request",
            )
        )
    seen: set[str] = set()
    for check in review["checks"]:
        if check["rule_id"] in seen:
            findings.append(
                Finding("review.complete_evidence", "Duplicate rule result")
            )
        seen.add(check["rule_id"])
        if check["status"] == "fail" or not check["evidence"].strip():
            findings.append(
                Finding(check["rule_id"], "Failed check or missing evidence")
            )
        if (
            check["status"] == "not_applicable"
            and check["rule_id"] in required_rule_ids
        ):
            findings.append(
                Finding(
                    check["rule_id"], "Required applicable checks cannot be skipped"
                )
            )
    for missing in set(required_rule_ids) - seen:
        findings.append(
            Finding("review.complete_evidence", f"Missing required rule: {missing}")
        )
    return findings


def reconcile_operation(
    operation: dict[str, Any], provider_observation: dict[str, Any]
) -> RecoveryDecision:
    task_id = operation.get("provider_task_id") or provider_observation.get(
        "provider_task_id"
    )
    status = provider_observation.get("provider_status")
    if status == "succeeded":
        return RecoveryDecision(
            "download", task_id, "Recover the existing output; do not regenerate"
        )
    if status in ("failed", "cancelled", "expired", "moderation_rejected"):
        return RecoveryDecision(
            "review_failure",
            task_id,
            "Review failure evidence before authorizing a new operation",
        )
    if task_id:
        return RecoveryDecision("poll", task_id, "Resume the existing provider task")
    return RecoveryDecision(
        "hold",
        None,
        "Acceptance is unknown; reconcile or obtain an explicit retry decision",
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Read-only generation preflight; never calls a provider"
    )
    parser.add_argument("--project", type=Path, required=True)
    parser.add_argument("--request", type=Path, required=True)
    parser.add_argument("--capabilities", type=Path, required=True)
    parser.add_argument("--review", type=Path)
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument("--unit")
    scope.add_argument("--production-scope", action="store_true")
    parser.add_argument("--required-rule", action="append", default=[])
    args = parser.parse_args()
    try:
        request = json.loads(args.request.read_text())
        findings = validate_request(
            args.project, request, json.loads(args.capabilities.read_text()),
            unit_id=args.unit, production_scope=args.production_scope,
        )
        if not schema_findings(request, "generation-request.schema.json"):
            review = json.loads(args.review.read_text()) if args.review else None
            if args.review and review is None:
                findings.extend(validate_review(review, request.get("request_sha256", ""), args.required_rule))
            else:
                findings.extend(request_review_findings(args.project, request, review, args.required_rule))
    except (OSError, ValueError, TypeError, YAMLError) as error:
        findings = [Finding("input.readable", str(error))]
    print(
        json.dumps(
            {"ok": not findings, "findings": [asdict(f) for f in findings]}, indent=2
        )
    )
    return int(bool(findings))


if __name__ == "__main__":
    raise SystemExit(main())
