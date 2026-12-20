"""Offline operation lifecycle checks for PLAN_SEEDANCE_MODEL_COMPATIBILITY.md."""
from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from datetime import UTC, datetime, timedelta
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".agents/scripts"))
import draft_ledger
import operation_store
import prepare_request
import seedance_constraints
import validate_request

REGULAR = "dreamina-seedance-2-6-261215"
FLASH = "dreamina-seedance-2-6-flash-261215"
FUTURE = "fixture-seedance-next"


def profile(model=REGULAR):
    now = datetime.now(UTC)
    return {
        "schema_version": 2, "profile_id": "fixture", "provider": "modelark",
        "model": model, "operation": "generate", "operations": ["generate"],
        "transport": "seed-mcp", "tool_schema_revision": "offline-1",
        "verified_at": (now - timedelta(minutes=5)).isoformat(),
        "valid_from": (now - timedelta(hours=1)).isoformat(),
        "expires_at": (now + timedelta(hours=1)).isoformat(),
        "support": "verified", "source": "Offline fixture only",
        "access": {"status": "verified", "project_scoped": True, "source": "Offline test"},
        "workspace_policy": {"preview_required": True},
        "parameters": {
            "resolution": {"enum": ["720p", "1080p"]},
            "duration": {"type": "integer", "maximum": 10},
        },
        "reference_roles": [], "max_references": 0, "modality_limits": {},
        "parameter_constraints": [],
        "preview": {
            "native_draft": "unsupported", "promotion": "unsupported", "ordinary_preview": "supported",
        },
    }


class ExecutionStages(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        (self.root / "studio").mkdir()
        (self.root / "project.md").write_text("---\napproval_mode: approve_for_me\n---\n")
        (self.root / "prompt.md").write_text("A cup turns.")
        self.path = self.root / "task_ids.json"

    def prepare(self, caps, stage="ordinary_preview", *, asset="cup", params=None, extra=()):
        (self.root / "caps.json").write_text(json.dumps(caps))
        argv = [
            "--project", str(self.root), "--asset", asset, "--operation-id", asset,
            "--prompt", "prompt.md", "--model", caps["model"], "--operation", caps["operations"][0],
            "--expected-output", f"{asset}.mp4", "--transport", "seed-mcp",
            "--capabilities", "caps.json", "--write", "--register", *extra,
        ]
        if caps.get("schema_version") == 2:
            argv.extend(["--provider", "modelark", "--tool-schema-revision", "offline-1"])
        if stage:
            argv.extend(["--execution-stage", stage])
        for key, value in (params if params is not None else {"resolution": "720p"}).items():
            argv.extend(["--param", f"{key}={json.dumps(value)}"])
        args = prepare_request.parser().parse_args(argv)
        result, findings = prepare_request.run(args)
        if findings:
            raise ValueError("; ".join(f.message for f in findings))
        return result

    def submit(self, asset="cup"):
        operation_store.transition_operation(self.root, asset, "prepared", "submitting")

    def test_nonlegacy_evidence_stage_and_controls_are_required_before_writes(self):
        for model in (REGULAR, FLASH, FUTURE):
            for case in ("legacy", "tool", "unknown", "unverified", "missing", "false", "no_preview"):
                with self.subTest(model=model, case=case):
                    caps = profile(model)
                    stage, params = "ordinary_preview", {"resolution": "720p"}
                    if case == "legacy":
                        del caps["schema_version"]
                    elif case == "tool":
                        caps["operation"] = "seedance_create_task"
                        caps["operations"] = [caps["operation"]]
                    elif case == "unknown":
                        caps["preview"]["ordinary_preview"] = "unknown"
                    elif case == "unverified":
                        caps["support"] = "unsupported"
                    elif case == "missing":
                        stage = None
                    elif case == "false":
                        caps["parameters"]["draft"] = {"type": "boolean"}
                        params["draft"] = False
                    else:
                        stage = "direct_final"
                    with self.assertRaises(ValueError):
                        self.prepare(caps, stage, params=params)
                    self.assertFalse(self.path.exists())
                    self.assertFalse((self.root / "requests").exists())

    def test_standalone_write_needs_a_bound_profile(self):
        args = prepare_request.parser().parse_args([
            "--project", str(self.root), "--asset", "cup", "--prompt", "prompt.md",
            "--model", REGULAR, "--operation", "generate", "--expected-output", "cup.mp4",
            "--execution-stage", "ordinary_preview", "--param", "resolution=720p", "--write",
        ])
        with self.assertRaises(ValueError):
            prepare_request.run(args)
        self.assertFalse((self.root / "requests").exists())

    def test_older_flash_allows_ordinary_480p_without_creating_a_native_source(self):
        caps = profile("dreamina-seedance-2-5-flash-261115")
        caps["parameters"]["resolution"]["enum"] = ["480p", "720p"]
        self.prepare(caps, params={"resolution": "480p"})
        self.select()
        self.assertFalse((self.root / "drafts.json").exists())

    def test_current_models_block_false_native_claims_and_480p(self):
        for model in (REGULAR, FLASH):
            caps = profile(model)
            caps["parameters"]["resolution"]["enum"].append("480p")
            with self.assertRaises(ValueError):
                self.prepare(caps, params={"resolution": "480p"})
            caps["parameters"]["draft_task_id"] = {"type": "string"}
            with self.assertRaises(ValueError):
                self.prepare(caps, params={"resolution": "720p", "draft_task_id": "task-a"})
            caps["parameters"]["draft"] = {"type": "boolean"}
            caps["preview"]["native_draft"] = "supported"
            caps["native_controls"] = {"draft_resolutions": ["720p"]}
            with self.assertRaises(ValueError):
                self.prepare(caps, "native_draft", params={"resolution": "720p", "draft": True})
        self.assertFalse(self.path.exists())

    def test_explicit_access_denial_blocks_even_when_the_operation_is_verified(self):
        caps = profile()
        caps["access"]["status"] = "unsupported"
        with self.assertRaises(ValueError):
            self.prepare(caps)
        self.assertFalse(self.path.exists())

    def test_flash_requires_scoped_access_but_can_run_as_ordinary(self):
        caps = profile(FLASH)
        caps["access"]["project_scoped"] = False
        with self.assertRaises(ValueError):
            self.prepare(caps)
        caps["access"]["project_scoped"] = True
        self.prepare(caps)
        self.submit()
        self.assertFalse((self.root / "drafts.json").exists())

    def test_strict_review_and_expiry_are_checked_at_their_lifecycle_boundaries(self):
        (self.root / "project.md").write_text("---\napproval_mode: approve_for_me\nreview_mode: strict\n---\n")
        caps = profile()
        with self.assertRaisesRegex(ValueError, "review"):
            self.prepare(caps)
        args = prepare_request.parser().parse_args([
            "--project", str(self.root), "--asset", "cup", "--operation-id", "cup",
            "--prompt", "prompt.md", "--model", REGULAR, "--operation", "generate",
            "--expected-output", "cup.mp4", "--transport", "seed-mcp", "--capabilities", "caps.json",
            "--provider", "modelark", "--tool-schema-revision", "offline-1", "--param", "resolution=720p",
            "--execution-stage", "ordinary_preview",
        ])
        request = prepare_request.build_request(self.root, args)
        report = {
            "schema_version": 1, "request_sha256": request["request_sha256"], "reviewer_status": "complete",
            "checks": [{"rule_id": "references.ordered_bindings", "status": "pass", "evidence": "No references."}],
        }
        operation_store.prepare_operation(self.root, request, caps, report, [])
        before = self.path.read_bytes()
        with patch.object(validate_request, "datetime", wraps=datetime) as clock:
            clock.now.return_value = datetime.fromisoformat(caps["expires_at"])
            with self.assertRaisesRegex(ValueError, "expired"):
                self.submit()
        self.assertEqual(before, self.path.read_bytes())

    def test_direct_final_and_digest_bind_stage(self):
        caps = profile()
        caps["workspace_policy"]["preview_required"] = False
        self.prepare(caps, "direct_final")
        record = operation_store.read_registry(self.path)["tasks"][0]
        record["extensions"]["execution_stage"] = "ordinary_preview"
        self.assertTrue(validate_request.request_hash_findings(self.root, record))
        self.submit()

    def test_snapshot_cannot_insert_or_advance_and_changed_prompt_blocks_submission(self):
        self.prepare(profile())
        (self.root / "prompt.md").write_text("Changed.")
        before = self.path.read_bytes()
        for mutation in ("append", "submit"):
            snapshot = operation_store.read_registry(self.path)
            if mutation == "append":
                snapshot["tasks"].append(dict(snapshot["tasks"][0], operation_id="other", asset_id="other"))
            else:
                snapshot["tasks"][0]["submission_status"] = "submitting"
            with self.assertRaises(ValueError):
                operation_store.replace_registry(self.path, snapshot)
        with self.assertRaises(ValueError):
            self.submit()
        self.assertEqual(before, self.path.read_bytes())

    def select(self):
        self.submit()
        operation_store.transition_operation(
            self.root, "cup", "submitting", "terminal", provider_task_id="task-a", provider_status="succeeded",
        )
        (self.root / "cup.mp4").write_bytes(b"offline fixture")
        (self.root / "decisions").mkdir()

        def digest(relative):
            return hashlib.sha256((self.root / relative).read_bytes()).hexdigest()

        review = {
            "schema_version": 1, "artifact_path": "cup.mp4", "artifact_sha256": digest("cup.mp4"),
            "status": "pass", "inspection_method": "full playback with sound", "coverage": "full clip",
            "checks": [{"criterion": "motion", "status": "pass", "evidence": "The cup turns."}],
            "observations": ["One turn."], "limitations": [], "recommendation": "Select.",
        }
        (self.root / "review.json").write_text(json.dumps(review))
        source = "requests/request_cup.json"
        decision = {
            "schema_version": 1, "decision_id": "pick", "decision_type": "variant_selection",
            "asset_id": "cup", "subject_path": "cup.mp4", "selected_variant": "cup.mp4",
            "selected_sha256": digest("cup.mp4"), "actor": "agent", "approval_mode": "approve_for_me",
            "project_sha256": digest("project.md"), "result": "approved", "review_path": "review.json",
            "review_sha256": digest("review.json"), "upstream_sha256": {source: digest(source)},
            "reason": "Clear movement", "decided_at": "2026-12-20T00:00:00Z",
        }
        (self.root / "decisions/pick.json").write_text(json.dumps(decision))

    def test_ordinary_final_preserves_selection_and_checks_it_again_at_submission(self):
        caps = profile()
        self.prepare(caps)
        self.select()
        lineage = ("--ordinary-final-source", "cup", "--ordinary-final-decision", "decisions/pick.json")
        with self.assertRaises(ValueError):
            self.prepare(caps, "ordinary_final", asset="other", extra=lineage,
                         params={"resolution": "1080p", "duration": 9})
        self.prepare(caps, "ordinary_final", asset="final", extra=lineage, params={"resolution": "1080p"})
        before = self.path.read_bytes()
        (self.root / "cup.mp4").write_bytes(b"changed")
        with self.assertRaises(ValueError):
            self.submit("final")
        self.assertEqual(self.path.read_bytes(), before)
        (self.root / "cup.mp4").write_bytes(b"offline fixture")
        self.submit("final")

    def future(self, promote):
        caps = profile(FUTURE)
        caps["parameters"]["draft"] = {"type": "boolean"}
        caps["preview"]["native_draft"] = "supported"
        caps["native_controls"] = {"draft_resolutions": ["720p"]}
        if promote:
            caps["parameters"]["draft_task_id"] = {"type": "string"}
            caps["preview"]["promotion"] = "supported"
            caps["native_controls"].update(
                final_resolutions=["1080p"], lifetime_days=3, timestamp_basis="acknowledgment_utc_date",
            )
        self.prepare(caps, "native_draft", params={"resolution": "720p", "draft": True})
        self.select()
        return caps

    def test_new_restrictions_block_submission_but_allow_recovery_of_returned_ids(self):
        caps = profile(FUTURE)
        caps["parameters"]["draft"] = {"type": "boolean"}
        caps["preview"]["native_draft"] = "supported"
        caps["native_controls"] = {"draft_resolutions": ["720p"]}
        for asset in ("cup", "pending"):
            self.prepare(caps, "native_draft", asset=asset, params={"resolution": "720p", "draft": True})
        self.submit()
        restrictions = {"schema_version": 1, "models": {FUTURE: {
            "native_draft": False, "promotion": False, "provisional": False, "resolutions": ["720p"],
        }}}
        changed = self.root / "new-restrictions.json"
        changed.write_text(json.dumps(restrictions))
        with patch.object(seedance_constraints, "CONSTRAINTS", changed):
            with self.assertRaises(ValueError):
                self.submit("pending")
            operation_store.transition_operation(
                self.root, "cup", "submitting", "terminal", provider_task_id="accepted", provider_status="failed",
            )
            self.assertEqual(draft_ledger.read_ledger(self.root)["drafts"][0]["draft_task_id"], "accepted")

    def test_native_capture_does_not_imply_promotion(self):
        caps = self.future(False)
        self.assertIsNone(draft_ledger.read_ledger(self.root)["drafts"][0]["expires"])
        self.assertFalse(draft_ledger.report(self.root, draft_ledger.today())[0]["expiring_soon"])
        with self.assertRaises(ValueError):
            self.prepare(caps, "promotion", asset="final", params={"resolution": "1080p", "draft_task_id": "task-a"})

    def test_future_native_promotion_obeys_verified_window(self):
        caps = self.future(True)
        today = draft_ledger.today()
        draft_ledger.record_draft(self.root, "cup", "cup", "task-a", today, status="approved")
        self.prepare(caps, "promotion", asset="final", params={"resolution": "1080p", "draft_task_id": "task-a"})
        before = self.path.read_bytes()
        with patch.object(draft_ledger, "today", return_value=today + timedelta(days=4)), self.assertRaises(ValueError):
            self.submit("final")
        self.assertEqual(before, self.path.read_bytes())
        self.submit("final")
