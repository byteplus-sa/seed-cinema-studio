import copy
import json
import subprocess
import sys
import unittest
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path
from unittest.mock import patch

import test_request_validation as fixtures

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".agents/scripts"))
import draft_ledger
import operation_store


class DraftRetentionTests(unittest.TestCase):
    def setUp(self):
        fixture = fixtures.RequestValidationTests()
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        self.root = fixture.root
        self.request = fixture.request
        (self.root / "prompt.md").write_text("A quiet held shot.\n")
        self.request.update(
            model=fixtures.DRAFT_MODEL, references=[],
            params={"draft": True, "resolution": "480p"},
            prompt_sha256=fixture.hash("prompt.md"),
        )
        fixture.rehash()
        self.caps = fixture.caps
        self.caps.update(model=fixtures.DRAFT_MODEL, reference_roles=[], max_references=0)
        self.caps["parameters"].update(
            draft={"type": "boolean"}, draft_task_id={"type": "string"},
            resolution={"enum": ["480p", "1080p"]},
        )
        self.path = self.root / "task_ids.json"

    def prepare(self, name="draft"):
        candidate = copy.deepcopy(self.request)
        candidate["operation_id"] = candidate["asset_id"] = name
        operation_store.prepare_operation(self.root, candidate, self.caps, None, [])
        operation_store.transition_operation(self.root, name, "prepared", "submitting")
        return candidate

    def acknowledge(self, name="draft", task_id="provider-draft"):
        operation_store.transition_operation(
            self.root, name, "submitting", "acknowledged",
            provider_task_id=task_id, provider_status="running",
        )

    def drafts(self):
        return draft_ledger.read_ledger(self.root)["drafts"]

    def test_acknowledgment_captures_draft_without_selection_or_output(self):
        candidate = self.prepare()
        self.assertFalse((self.root / "drafts.json").exists())
        with patch.object(draft_ledger, "today", return_value=date(2026, 12, 5)):
            self.acknowledge()
        entry = self.drafts()[0]
        self.assertEqual(entry["operation_id"], "draft")
        self.assertEqual(entry["asset"], "draft")
        self.assertEqual(entry["draft_task_id"], "provider-draft")
        self.assertEqual(entry["request_sha256"], candidate["request_sha256"])
        self.assertEqual(entry["submitted"], "2026-12-05")
        self.assertEqual(entry["expires"], "2026-12-12")
        self.assertEqual(entry["status"], "drafted")
        self.assertIsNone(entry["take"])
        self.assertIsNone(entry["final_operation_id"])

    def test_direct_terminal_responses_capture_every_returned_id(self):
        for status in ("failed", "cancelled", "expired", "succeeded"):
            with self.subTest(status=status):
                self.prepare(status)
                operation_store.transition_operation(
                    self.root, status, "submitting", "terminal",
                    provider_task_id=f"provider-{status}", provider_status=status,
                )
        self.assertEqual(len(self.drafts()), 4)
        self.assertEqual({entry["status"] for entry in self.drafts()}, {"drafted"})

    def test_rejection_without_provider_id_does_not_invent_a_draft(self):
        self.prepare()
        operation_store.transition_operation(
            self.root, "draft", "submitting", "terminal", provider_status="rejected",
        )
        self.assertFalse((self.root / "drafts.json").exists())
        self.assertIsNone(operation_store.read_registry(self.path)["tasks"][0]["provider_task_id"])

    def test_unknown_submission_recovers_once_without_resubmission(self):
        self.prepare()
        operation_store.transition_operation(self.root, "draft", "submitting", "submission_unknown")
        self.assertEqual(self.drafts(), [])
        operation_store.transition_operation(
            self.root, "draft", "submission_unknown", "acknowledged",
            provider_task_id="provider-draft",
        )
        before = (self.root / "drafts.json").read_bytes()
        operation_store.transition_operation(self.root, "draft", "acknowledged", "acknowledged")
        self.assertEqual((self.root / "drafts.json").read_bytes(), before)
        with self.assertRaises(ValueError):
            operation_store.transition_operation(self.root, "draft", "acknowledged", "submitting")

    def test_snapshot_writer_also_captures_new_draft_ids(self):
        self.prepare()
        snapshot = operation_store.read_registry(self.path)
        snapshot["tasks"][0].update(submission_status="acknowledged", provider_task_id="provider-draft")
        operation_store.replace_registry(self.path, snapshot)
        self.assertEqual(self.drafts()[0]["draft_task_id"], "provider-draft")

    def test_failed_rejected_and_superseded_attempts_remain_separate(self):
        self.prepare()
        self.acknowledge()
        operation_store.transition_operation(
            self.root, "draft", "acknowledged", "terminal", provider_status="failed",
        )
        snapshot = operation_store.read_registry(self.path)
        snapshot["tasks"][0]["review_status"] = "rejected"
        operation_store.replace_registry(self.path, snapshot)
        self.prepare("retry")
        self.acknowledge("retry", "provider-retry")
        self.assertEqual([entry["operation_id"] for entry in self.drafts()], ["draft", "retry"])
        rows = draft_ledger.report(self.root, draft_ledger.today())
        self.assertEqual(rows[0]["provider_status"], "failed")
        self.assertEqual(rows[0]["review_status"], "rejected")
        self.assertEqual(rows[0]["submission_status"], "terminal")
        self.assertEqual(rows[1]["provider_task_id"], "provider-retry")
        with self.assertRaises(ValueError):
            operation_store.transition_operation(self.root, "draft", "terminal", "submitting")

    def test_recorded_provider_id_cannot_be_replaced_or_cleared(self):
        self.prepare()
        self.acknowledge()
        before = self.path.read_bytes()
        for replacement in (None, "", " ", "different"):
            with self.subTest(replacement=replacement):
                snapshot = operation_store.read_registry(self.path)
                snapshot["tasks"][0]["provider_task_id"] = replacement
                with self.assertRaises(ValueError):
                    operation_store.replace_registry(self.path, snapshot)
                self.assertEqual(self.path.read_bytes(), before)
        operation_store.transition_operation(
            self.root, "draft", "acknowledged", "terminal", provider_task_id=None,
            provider_status="failed",
        )
        self.assertEqual(operation_store.read_registry(self.path)["tasks"][0]["provider_task_id"], "provider-draft")

    def test_blank_new_provider_ids_are_rejected_without_writes(self):
        self.prepare()
        before = self.path.read_bytes()
        for task_id in ("", " ", "\n"):
            with self.subTest(task_id=task_id), self.assertRaises(ValueError):
                operation_store.transition_operation(
                    self.root, "draft", "submitting", "terminal",
                    provider_task_id=task_id, provider_status="failed",
                )
            self.assertEqual(self.path.read_bytes(), before)

    def test_provider_id_cannot_be_assigned_to_a_second_operation(self):
        self.prepare()
        self.acknowledge()
        self.prepare("retry")
        before = self.path.read_bytes()
        with self.assertRaises(ValueError):
            self.acknowledge("retry", "provider-draft")
        self.assertEqual(self.path.read_bytes(), before)

    def test_expiry_is_read_only_and_does_not_remove_history(self):
        self.prepare()
        self.acknowledge()
        before = (self.root / "drafts.json").read_bytes()
        rows = draft_ledger.report(self.root, date(2099, 1, 1))
        self.assertEqual(rows[0]["status"], "expired")
        self.assertEqual(rows[0]["draft_task_id"], "provider-draft")
        self.assertEqual((self.root / "drafts.json").read_bytes(), before)

    def test_unchanged_historical_ids_are_not_backfilled(self):
        candidate = self.prepare()
        candidate.update(submission_status="acknowledged", provider_task_id="historical")
        self.path.write_text(json.dumps({"schema_version": 1, "tasks": [candidate]}))
        operation_store.transition_operation(
            self.root, "draft", "acknowledged", "terminal", provider_status="failed",
        )
        self.assertFalse((self.root / "drafts.json").exists())

    def test_ordinary_preview_is_not_recorded_as_native_draft(self):
        self.request.update(model="fixture-model", params={"resolution": "480p"})
        self.caps["model"] = "fixture-model"
        self.request["request_sha256"] = fixtures.validation.compute_request_hash(
            (self.root / "prompt.md").read_bytes(), [], "fixture-model", "generate",
            self.request["params"],
        )
        self.prepare()
        self.acknowledge()
        self.assertFalse((self.root / "drafts.json").exists())

    def test_ledger_failure_preserves_registry_id_and_reports_recovery(self):
        self.prepare()
        (self.root / "drafts.json").write_text('{"schema_version": 99}')
        with self.assertRaisesRegex(ValueError, "Registry saved.*do not resubmit"):
            self.acknowledge()
        self.assertEqual(operation_store.read_registry(self.path)["tasks"][0]["provider_task_id"], "provider-draft")
        self.assertEqual((self.root / "drafts.json").read_text(), '{"schema_version": 99}')

    def test_failed_registry_write_does_not_create_phantom_draft(self):
        self.prepare()
        before = self.path.read_bytes()
        with (
            patch.object(operation_store.os, "replace", side_effect=OSError("write failed")),
            self.assertRaises(OSError),
        ):
            self.acknowledge()
        self.assertEqual(self.path.read_bytes(), before)
        self.assertEqual(self.drafts(), [])

    def test_id_recorded_during_unknown_submission_is_captured_on_acknowledgment(self):
        self.prepare()
        operation_store.transition_operation(
            self.root, "draft", "submitting", "submission_unknown",
            provider_task_id="provider-draft",
        )
        operation_store.transition_operation(self.root, "draft", "submission_unknown", "acknowledged")
        self.assertEqual(self.drafts()[0]["draft_task_id"], "provider-draft")

    def test_historical_adoption_does_not_invent_a_submission_date(self):
        operation_store.adopt_submitted_operation(
            self.root, self.request, self.caps, None, [], "historical", "succeeded", True,
        )
        self.assertEqual(self.drafts(), [])
        entry = draft_ledger.record_draft(
            self.root, self.request["asset_id"], self.request["operation_id"],
            "historical", date(2026, 1, 1),
        )
        self.assertEqual(entry["submitted"], "2026-01-01")

    def test_late_id_on_terminal_operation_is_captured_without_reopening(self):
        self.prepare()
        operation_store.transition_operation(
            self.root, "draft", "submitting", "terminal", provider_status="failed",
        )
        snapshot = operation_store.read_registry(self.path)
        snapshot["tasks"][0]["provider_task_id"] = "late-provider-id"
        operation_store.replace_registry(self.path, snapshot)
        self.assertEqual(self.drafts()[0]["draft_task_id"], "late-provider-id")
        self.assertEqual(operation_store.read_registry(self.path)["tasks"][0]["submission_status"], "terminal")

    def test_ledger_io_failure_can_be_recovered_without_a_provider_call(self):
        self.prepare()
        with (
            patch.object(draft_ledger, "_write_ledger", side_effect=OSError("disk full")),
            self.assertRaisesRegex(ValueError, "Registry saved.*do not resubmit"),
        ):
            self.acknowledge()
        stored = operation_store.read_registry(self.path)["tasks"][0]
        self.assertEqual(stored["provider_task_id"], "provider-draft")
        draft_ledger.record_draft(
            self.root, "draft", "draft", stored["provider_task_id"], draft_ledger.today(),
        )
        self.assertEqual(len(self.drafts()), 1)

    def test_premium_draft_is_also_captured(self):
        self.request["model"] = self.caps["model"] = "dreamina-seedance-2-5-premium-260915"
        self.request["request_sha256"] = fixtures.validation.compute_request_hash(
            (self.root / "prompt.md").read_bytes(), [], self.request["model"], "generate",
            self.request["params"],
        )
        self.prepare()
        self.acknowledge()
        self.assertEqual(self.drafts()[0]["draft_task_id"], "provider-draft")

    def test_concurrent_acknowledgments_capture_only_the_winner(self):
        self.prepare()

        def attempt(task_id):
            try:
                self.acknowledge(task_id=task_id)
                return task_id
            except ValueError:
                return None

        with ThreadPoolExecutor(max_workers=2) as workers:
            outcomes = list(workers.map(attempt, ("provider-a", "provider-b")))
        winners = [value for value in outcomes if value]
        self.assertEqual(len(winners), 1)
        self.assertEqual([entry["draft_task_id"] for entry in self.drafts()], winners)

    def test_ledger_history_cannot_be_deleted_or_reassigned(self):
        self.prepare()
        self.acknowledge()
        before = (self.root / "drafts.json").read_bytes()
        with self.assertRaises(ValueError):
            draft_ledger.write_ledger(self.root, {"schema_version": 1, "drafts": []})
        document = draft_ledger.read_ledger(self.root)
        document["drafts"][0]["operation_id"] = "retry"
        with self.assertRaises(ValueError):
            draft_ledger.write_ledger(self.root, document)
        self.assertEqual((self.root / "drafts.json").read_bytes(), before)

    def test_promotion_retains_source_and_final_ids_without_approving_output(self):
        self.prepare()
        self.acknowledge()
        operation_store.transition_operation(
            self.root, "draft", "acknowledged", "terminal", provider_status="succeeded",
        )
        snapshot = operation_store.read_registry(self.path)
        snapshot["tasks"][0]["review_status"] = "approved"
        operation_store.replace_registry(self.path, snapshot)
        draft_ledger.record_draft(
            self.root, "draft", "draft", "provider-draft", draft_ledger.today(), status="approved",
        )
        self.request["params"] = {"draft_task_id": "provider-draft", "resolution": "1080p"}
        self.request["extensions"] = {"draft_promotion": {
            "operation_id": "draft", "draft_task_id": "provider-draft",
            "request_sha256": snapshot["tasks"][0]["request_sha256"],
        }}
        self.request["request_sha256"] = fixtures.validation.compute_request_hash(
            (self.root / "prompt.md").read_bytes(), [], self.request["model"], "generate",
            self.request["params"],
        )
        self.prepare("final")
        self.acknowledge("final", "provider-final")
        draft_ledger.record_draft(
            self.root, "draft", "draft", "provider-draft", draft_ledger.today(),
            final_operation_id="final",
        )
        operation_store.transition_operation(
            self.root, "final", "acknowledged", "terminal", provider_status="failed",
        )
        self.assertEqual(len(self.drafts()), 1)
        self.assertEqual(self.drafts()[0]["draft_task_id"], "provider-draft")
        self.assertEqual(self.drafts()[0]["final_operation_id"], "final")
        rows = draft_ledger.report(self.root, draft_ledger.today())
        self.assertEqual(rows[0]["promotion_attempts"][0]["operation_id"], "final")
        self.assertEqual(rows[0]["promotion_attempts"][0]["provider_task_id"], "provider-final")
        self.assertEqual(rows[0]["promotion_attempts"][0]["provider_status"], "failed")
        self.assertNotEqual(rows[0]["promotion_attempts"][0]["review_status"], "approved")

    def test_cli_list_reads_automatically_captured_history(self):
        self.prepare()
        self.acknowledge()
        result = subprocess.run(
            [sys.executable, "-B", draft_ledger.__file__, "list", str(self.root)],
            capture_output=True, text=True, timeout=10, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)[0]["operation_id"], "draft")


class ScopedDraftRetentionTests(unittest.TestCase):
    def setUp(self):
        import prepare_request
        from test_production_context import ProductionContextTests

        fixture = ProductionContextTests()
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        self.root = fixture.root
        fixture.write("production.json", json.dumps(fixture.manifest))
        fixture.write("units/ep001/studio/index.html", "<html></html>")
        fixture.write("units/ep001/studio/hyperframes.json", "{}")
        fixture.write("scenes/scene-001/prompt.md", "A quiet held shot.\n")
        self.request = prepare_request.build_request(
            self.root, prepare_request.parser().parse_args([
                "--project", str(self.root), "--unit", "ep001", "--asset", "draft",
                "--operation-id", "draft", "--model", fixtures.DRAFT_MODEL,
                "--operation", "generate", "--param", "resolution=480p", "--param", "draft=true",
                "--prompt", "scenes/scene-001/prompt.md",
                "--expected-output", "scenes/scene-001/take.mp4",
            ]),
        )
        caps = {
            "model": fixtures.DRAFT_MODEL, "source": "offline fixture",
            "verified_at": "2026-12-05T00:00:00Z", "operations": ["generate"],
            "parameters": {"resolution": {"enum": ["480p"]}, "draft": {"type": "boolean"}},
            "reference_roles": [], "max_references": 0,
        }
        operation_store.prepare_operation(self.root, self.request, caps, None, [], unit_id="ep001")
        operation_store.transition_operation(self.root, "draft", "prepared", "submitting")

    def test_late_capture_preserves_original_context_without_granting_approval(self):
        (self.root / "units/ep001/unit.md").write_text("Changed after submission.\n")
        operation_store.transition_operation(
            self.root, "draft", "submitting", "terminal",
            provider_task_id="provider-draft", provider_status="failed",
        )
        entry = draft_ledger.read_ledger(self.root)["drafts"][0]
        self.assertEqual(entry["context"], self.request["context"])
        self.assertEqual(entry["request_sha256"], self.request["request_sha256"])
        self.assertEqual(entry["status"], "drafted")
        before = (self.root / "drafts.json").read_bytes()
        with self.assertRaises(ValueError):
            draft_ledger.record_draft(
                self.root, "draft", "draft", "provider-draft", draft_ledger.today(), status="approved",
            )
        self.assertEqual((self.root / "drafts.json").read_bytes(), before)

    def test_successful_capture_still_requires_selection_for_promotion(self):
        operation_store.transition_operation(
            self.root, "draft", "submitting", "terminal",
            provider_task_id="provider-draft", provider_status="succeeded",
        )
        task = operation_store.read_registry(self.root / "task_ids.json")["tasks"][0]
        self.assertEqual(task["review_status"], "review")
        with self.assertRaises(ValueError):
            draft_ledger.require_promotable_draft(self.root, task, "final")


if __name__ == "__main__":
    unittest.main()
