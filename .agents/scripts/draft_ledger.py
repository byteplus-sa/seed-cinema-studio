from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from typing import Any

from operation_store import (
    lifecycle_scope_findings,
    registry_lock,
    selection_lock,
    validate_layout,
)
from validate_request import (
    contained_path,
    draft_promotion_findings,
    draft_selected,
    execution_profile,
    native_draft_findings,
    native_lifetime_days,
    native_task_identity_supported,
    native_task_supported,
    record_scope_findings,
    request_hash_findings,
    schema_findings,
)

EXPIRY_WARNING_DAYS = 2
LEDGER_FILE = "drafts.json"
REGISTRY_FILE = "task_ids.json"
STATUSES = ("drafted", "approved", "promoted", "expired")


def today() -> date:
    return datetime.now(UTC).date()


def read_json(path: Path, default: Any) -> Any:
    if path.is_symlink():
        raise ValueError("Ledger and registry must not be symlinks")
    if not path.is_file():
        return default
    return json.loads(path.read_text())


def read_ledger(project: Path) -> dict[str, Any]:
    ledger = read_json(project / LEDGER_FILE, {"schema_version": 1, "drafts": []})
    if not isinstance(ledger, dict) or ledger.get("schema_version") != 1 or not isinstance(ledger.get("drafts"), list):
        raise ValueError(f"{LEDGER_FILE} is not a version 1 draft ledger")
    return ledger


def require_promotable_draft(
    project: Path, task: dict[str, Any], final_operation_id: str,
) -> None:
    entries = [
        entry for entry in read_ledger(project)["drafts"]
        if isinstance(entry, dict) and entry.get("draft_task_id") == task["provider_task_id"]
    ]
    if len(entries) != 1:
        raise ValueError("Promotion requires one registered draft ledger entry")
    entry = entries[0]
    expected = {
        "operation_id": task["operation_id"], "draft_task_id": task["provider_task_id"],
        "prompt_sha256": task["prompt_sha256"], "request_sha256": task["request_sha256"],
        "context": task.get("context"),
    }
    if execution_profile(task) is not None:
        expected.update(
            model=task["model"], operation=task["operation"], transport=task["transport"],
            execution_profile=execution_profile(task),
        )
    if any(entry.get(key) != value for key, value in expected.items()):
        raise ValueError("Draft ledger identity differs from the registered draft")
    if entry.get("status") != "approved" and not (
        entry.get("status") == "promoted" and entry.get("final_operation_id") == final_operation_id
    ):
        raise ValueError("Promotion requires an approved draft ledger entry")
    try:
        submitted = date.fromisoformat(entry["submitted"])
        expires = date.fromisoformat(entry["expires"])
    except (KeyError, ValueError, TypeError) as error:
        raise ValueError("Draft ledger dates are invalid") from error
    if expires != expiry_for(submitted, task) or not submitted <= today() <= expires:
        raise ValueError("Draft is outside its verified promotion window")
    if (task.get("schema_version") == 3 or execution_profile(task) is not None) and (
        not native_task_supported(task)
        or request_hash_findings(project, task)
        or record_scope_findings(project, task, context=task.get("context"))
        or task["submission_status"] != "terminal"
        or task["provider_status"] != "succeeded"
        or not draft_selected(project, task, require_decision=True)
    ):
        raise ValueError("Promotion requires the current hash-bound selected successful native task")


def write_ledger(project: Path, ledger: dict[str, Any]) -> None:
    validate_layout(project)
    with selection_lock(project), registry_lock(project):
        _write_ledger(project, ledger)


def take_only_update(entry: dict[str, Any], existing: dict[str, Any] | None) -> bool:
    return (
        existing is not None
        and entry.get("take") is not None
        and {key: value for key, value in entry.items() if key != "take"}
        == {key: value for key, value in existing.items() if key != "take"}
    )


def validate_ledger_update(
    project: Path, ledger: dict[str, Any], *, authorizing_task_id: str | None = None,
) -> None:
    previous = {entry["draft_task_id"]: entry for entry in read_ledger(project)["drafts"]}
    identifiers = [entry["draft_task_id"] for entry in ledger["drafts"]]
    if len(identifiers) != len(set(identifiers)) or not set(previous).issubset(identifiers):
        raise ValueError("Draft ledger writes must preserve unique draft history")
    for entry in ledger["drafts"]:
        existing = previous.get(entry["draft_task_id"])
        explicit_authority = entry["draft_task_id"] == authorizing_task_id
        if entry == existing and not explicit_authority:
            continue
        historical_take = not explicit_authority and take_only_update(entry, existing)
        current_authority = explicit_authority or (
            not historical_take and (
                entry.get("status") in ("approved", "promoted")
                or entry.get("final_operation_id") is not None
            )
        )
        if existing is not None and any(
            entry.get(key) != existing.get(key) for key in (
                "asset", "operation_id", "draft_task_id", "prompt_sha256",
                "request_sha256", "context", "submitted", "expires",
                "model", "operation", "transport", "execution_profile",
            )
        ):
            raise ValueError("Draft identity is immutable")
        if existing is not None and existing.get("final_operation_id") not in (
            None, entry.get("final_operation_id"),
        ):
            raise ValueError("A recorded final operation cannot be replaced")
        if existing is not None and existing.get("take") not in (None, entry.get("take")):
            raise ValueError("A recorded draft take cannot be replaced")
        task = registry_task(project, entry["operation_id"])
        scope = (
            lifecycle_scope_findings(project, task)
            if task is not None and not current_authority
            else record_scope_findings(project, task or {}, context=entry.get("context"))
        )
        if scope:
            raise ValueError("; ".join(finding.message for finding in scope))
        profiled = task is not None and execution_profile(task) is not None
        if "context" not in entry and not (task and task.get("schema_version") == 3) and not profiled:
            continue
        if task is None or entry.get("context") != task.get("context"):
            raise ValueError("Draft ledger must match its registered scoped operation")
        if schema_findings(task, "generation-request.schema.json") or (
            not (
                native_task_identity_supported(task)
                if not current_authority else native_task_supported(task)
            )
            or task["params"].get("draft") is not True
            or task["provider_task_id"] != entry["draft_task_id"]
            or task["prompt_sha256"] != entry["prompt_sha256"]
            or task["request_sha256"] != entry["request_sha256"]
            or entry["status"] not in STATUSES
            or entry["expires"] != expiry_value(date.fromisoformat(entry["submitted"]), task)
        ):
            raise ValueError("Invalid registered scoped draft identity")
        if profiled and (
            entry.get("execution_profile") != execution_profile(task)
            or any(entry.get(key) != task[key] for key in ("model", "operation", "transport"))
        ):
            raise ValueError("Profile ledger requires unchanged hash-bound execution identity")
        if request_hash_findings(project, task):
            raise ValueError("Draft ledger requires the original request digest")
        if entry["take"] is not None:
            contained_path(project, entry["take"])
            if entry["take"] != task.get("extensions", {}).get("expected_output"):
                raise ValueError("Draft take must match its registered output")
        if entry["status"] in ("approved", "promoted") and (
            task["submission_status"] != "terminal"
            or task["provider_status"] != "succeeded"
            or not draft_selected(project, task, require_decision=True)
        ):
            raise ValueError("Draft approval requires successful output and a current selection")
        if current_authority and not (
            date.fromisoformat(entry["submitted"]) <= today()
            and (entry["expires"] is None or today() <= date.fromisoformat(entry["expires"]))
        ):
            raise ValueError("Draft is outside its verified promotion window")
        final_id = entry["final_operation_id"]
        if (entry["status"] == "promoted") != (final_id is not None):
            raise ValueError("Promoted draft requires its final operation")
        if final_id is not None:
            final = registry_task(project, final_id)
            if final is None or (
                final.get("context") != task.get("context")
                or final["params"].get("draft_task_id") != entry["draft_task_id"]
                or final["model"] != task["model"]
                or final["transport"] != task["transport"]
                or final["operation"] != task["operation"]
                or execution_profile(final) != execution_profile(task)
                or final["prompt_sha256"] != task["prompt_sha256"]
                or final["submission_status"] not in ("acknowledged", "terminal")
                or not final["provider_task_id"]
            ):
                raise ValueError("Promotion requires an acknowledged same-context final")
            if current_authority and (
                record_scope_findings(project, final, context=task.get("context"))
                or request_hash_findings(project, final)
                or native_draft_findings(final)
                or draft_promotion_findings(project, final)
            ):
                raise ValueError("Promotion requires current hash-bound final evidence")


def _write_ledger(
    project: Path, ledger: dict[str, Any], *, authorizing_task_id: str | None = None,
) -> None:
    if ledger.get("schema_version") != 1 or not isinstance(ledger.get("drafts"), list):
        raise ValueError("Invalid draft ledger")
    for entry in ledger.get("drafts", []):
        if "context" in entry and schema_findings(entry["context"], "production-context.schema.json"):
            raise ValueError("Invalid draft ledger context")
    validate_ledger_update(project, ledger, authorizing_task_id=authorizing_task_id)
    path = project / LEDGER_FILE
    if path.is_symlink():
        raise ValueError("Draft ledger must not be a symlink")
    descriptor, name = tempfile.mkstemp(prefix=".drafts-", suffix=".tmp", dir=project)
    temporary = Path(name)
    try:
        with os.fdopen(descriptor, "w") as stream:
            json.dump(ledger, stream, indent=2, allow_nan=False)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        temporary.replace(path)
        directory = os.open(project, os.O_RDONLY)
        try:
            os.fsync(directory)
        finally:
            os.close(directory)
    finally:
        temporary.unlink(missing_ok=True)


def expiry_for(submitted: date, task: dict[str, Any] | None = None) -> date | None:
    days = native_lifetime_days(task or {})
    if days is None:
        return None
    if days > (date.max - submitted).days:
        raise ValueError("Invalid draft expiry")
    return submitted + timedelta(days=days)


def expiry_value(submitted: date, task: dict[str, Any]) -> str | None:
    expiry = expiry_for(submitted, task)
    return expiry.isoformat() if expiry is not None else None


def effective_status(entry: dict[str, Any], on: date) -> str:
    if entry["status"] == "promoted":
        return "promoted"
    if entry["expires"] is not None and on > date.fromisoformat(entry["expires"]):
        return "expired"
    return entry["status"]


def days_left(entry: dict[str, Any], on: date) -> int | None:
    if entry["expires"] is None:
        return None
    return (date.fromisoformat(entry["expires"]) - on).days


def registry_task(project: Path, operation_id: str) -> dict[str, Any] | None:
    registry = read_json(project / REGISTRY_FILE, {"tasks": []})
    matches = [task for task in registry["tasks"] if task["operation_id"] == operation_id]
    if len(matches) > 1:
        raise ValueError("Registered operation identity is not unique")
    if matches and matches[0].get("provider_task_id") and sum(
        task.get("provider_task_id") == matches[0]["provider_task_id"] for task in registry["tasks"]
    ) != 1:
        raise ValueError("Registered provider task identity is not unique")
    return matches[0] if matches else None


def record_draft(
    project: Path,
    asset: str,
    operation_id: str,
    draft_task_id: str,
    submitted: date,
    take: str | None = None,
    status: str | None = None,
    final_operation_id: str | None = None,
) -> dict[str, Any]:
    validate_layout(project)
    task = registry_task(project, operation_id)
    if task is not None:
        scope = (
            record_scope_findings(project, task, context=task.get("context"))
            if status in ("approved", "promoted") or final_operation_id is not None
            else lifecycle_scope_findings(project, task)
        )
        if scope:
            raise ValueError("; ".join(finding.message for finding in scope))
    with selection_lock(project), registry_lock(project):
        return _record_draft(
            project, asset, operation_id, draft_task_id, submitted,
            take, status, final_operation_id,
        )


def _record_draft(
    project: Path, asset: str, operation_id: str, draft_task_id: str,
    submitted: date, take: str | None, status: str | None,
    final_operation_id: str | None,
) -> dict[str, Any]:
    if not draft_task_id.strip():
        raise ValueError("A draft needs its provider task ID")
    if status is not None and status not in STATUSES:
        raise ValueError(f"Status must be one of {', '.join(STATUSES)}")
    task = registry_task(project, operation_id)
    if task is None:
        raise ValueError(f"{operation_id} is not in {REGISTRY_FILE}")
    scope = (
        record_scope_findings(project, task, context=task.get("context"))
        if status in ("approved", "promoted") or final_operation_id is not None
        else lifecycle_scope_findings(project, task)
    )
    if scope:
        raise ValueError("; ".join(finding.message for finding in scope))
    if task.get("schema_version") == 3 and schema_findings(task, "generation-request.schema.json"):
        raise ValueError("Invalid scoped draft registry record")
    if "model" in task and (
        not (
            native_task_supported(task)
            if status in ("approved", "promoted") or final_operation_id is not None
            else native_task_identity_supported(task)
        )
        or task["provider_task_id"] != draft_task_id
    ):
        raise ValueError("Scoped drafts require a registered native Seedance task")
    if (task.get("schema_version") == 3 or execution_profile(task) is not None) and request_hash_findings(project, task):
        raise ValueError("Registered draft request hash is stale")
    if task["params"].get("draft") is not True:
        raise ValueError(f"{operation_id} was not prepared with draft=true")
    if task["provider_task_id"] not in (None, draft_task_id):
        raise ValueError(
            f"{operation_id} is registered with provider task {task['provider_task_id']}"
        )
    ledger = read_ledger(project)
    entry = next(
        (item for item in ledger["drafts"] if item["draft_task_id"] == draft_task_id),
        None,
    )
    if entry is not None and (
        entry["operation_id"] != operation_id or entry["asset"] != asset
        or entry["request_sha256"] != task["request_sha256"]
        or entry.get("context") != task.get("context")
    ):
        raise ValueError("Draft identity is immutable")
    if entry is None:
        entry = {
            "asset": asset,
            "operation_id": operation_id,
            "draft_task_id": draft_task_id,
            "prompt_sha256": task["prompt_sha256"],
            "request_sha256": task["request_sha256"],
            "take": take,
            "submitted": submitted.isoformat(),
            "expires": expiry_value(submitted, task),
            "status": "drafted",
            "final_operation_id": None,
        }
        if "context" in task:
            entry["context"] = dict(task["context"])
        if execution_profile(task) is not None:
            entry.update(
                model=task["model"], operation=task["operation"], transport=task["transport"],
                execution_profile=execution_profile(task),
            )
        ledger["drafts"].append(entry)
    if take is not None:
        if task.get("schema_version") == 3:
            contained_path(project, take)
            if take != task.get("extensions", {}).get("expected_output"):
                raise ValueError("Draft take must match its registered output")
        entry["take"] = take
    if final_operation_id is not None:
        final = registry_task(project, final_operation_id)
        if final is not None:
            scope = record_scope_findings(project, final, context=task.get("context"))
            if scope or final.get("context") != task.get("context"):
                raise ValueError("Final and draft must share the same current context")
        if final is None or final["params"].get("draft_task_id") != draft_task_id:
            raise ValueError(
                f"{final_operation_id} is not a final prepared with this draft_task_id"
            )
        entry["final_operation_id"] = final_operation_id
        status = status or "promoted"
    if status is not None:
        entry["status"] = status
    _write_ledger(
        project, ledger,
        authorizing_task_id=draft_task_id
        if status in ("approved", "promoted") or final_operation_id is not None else None,
    )
    return entry


def task_state(task: dict[str, Any] | None) -> dict[str, Any]:
    return {
        key: (task or {}).get(key) for key in (
            "operation_id", "provider_task_id", "submission_status",
            "provider_status", "review_status",
        )
    }


def report(project: Path, on: date) -> list[dict[str, Any]]:
    registry = read_json(project / REGISTRY_FILE, {"tasks": []})
    rows = []
    for entry in read_ledger(project)["drafts"]:
        status = effective_status(entry, on)
        remaining = days_left(entry, on)
        task = registry_task(project, entry["operation_id"])
        rows.append(
            {
                **task_state(task),
                "operation_id": entry["operation_id"],
                "asset": entry["asset"],
                "draft_task_id": entry["draft_task_id"],
                "status": status,
                "days_left": remaining,
                "expiring_soon": status in ("drafted", "approved")
                and remaining is not None and remaining <= EXPIRY_WARNING_DAYS,
                "final_operation_id": entry["final_operation_id"],
                "promotion_attempts": [
                    task_state(final) for final in registry["tasks"]
                    if final.get("params", {}).get("draft_task_id") == entry["draft_task_id"]
                ],
            }
        )
    return rows


def parser() -> argparse.ArgumentParser:
    root = argparse.ArgumentParser(description="Track Seedance drafts for later promotion")
    commands = root.add_subparsers(dest="command", required=True)
    record = commands.add_parser("record", help="Add or update a draft entry")
    record.add_argument("project", type=Path)
    record.add_argument("--asset", required=True)
    record.add_argument("--operation-id", required=True)
    record.add_argument("--draft-task-id", required=True)
    record.add_argument("--submitted", type=date.fromisoformat, default=None)
    record.add_argument("--take")
    record.add_argument("--status", choices=STATUSES)
    record.add_argument("--final-operation-id")
    listing = commands.add_parser("list", help="Report drafts, days left and promotion state")
    listing.add_argument("project", type=Path)
    listing.add_argument("--today", type=date.fromisoformat, default=None)
    return root


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    try:
        if args.command == "record":
            entry = record_draft(
                args.project,
                args.asset,
                args.operation_id,
                args.draft_task_id,
                args.submitted or today(),
                args.take,
                args.status,
                args.final_operation_id,
            )
            print(json.dumps(entry, indent=2))
            return 0
        rows = report(args.project, args.today or today())
    except (ValueError, KeyError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(json.dumps(rows, indent=2))
    return 2 if any(row["expiring_soon"] for row in rows) else 0


if __name__ == "__main__":
    raise SystemExit(main())
