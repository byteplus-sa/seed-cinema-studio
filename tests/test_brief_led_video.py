import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".agents/scripts"))
sys.path.insert(0, str(ROOT / ".agents/skills/showcase-html/scripts"))

import production_profiles
import selection_service
import studio_project
import test_prepare_request as request_fixtures
import test_production_context as context_fixtures
import validate_request
from production_context import (
    context_fingerprint_payload,
    resolve_context,
    resolve_production_context,
)


class BriefLedVideoTests(unittest.TestCase):
    def test_microdrama_new_legacy_and_explicit_serial_choices(self):
        resolve = production_profiles.resolve_brief
        neutral = resolve({"format": "micro-drama", "profile_revision": 2})
        self.assertEqual(neutral["profile"]["revision"], 2)
        self.assertEqual((neutral["production"], neutral["delivery"]), ({}, {}))
        legacy = resolve({"format": "micro-drama"})
        serial = resolve({"format": "micro-drama", "profile_revision": 2, "episode_recipe": "serial"})
        self.assertEqual(serial["production"], legacy["production"])
        self.assertEqual(serial["delivery"], legacy["delivery"])
        chosen = resolve({"format": "micro-drama", "profile_revision": 2, "episode_recipe": "serial",
                          "delivery": {"cards": []}, "production": {"beats": []}})
        self.assertEqual((chosen["delivery"]["cards"], chosen["production"]["beats"]), ([], []))

    def test_invalid_profile_choices_do_not_fall_back(self):
        for metadata in ({"profile_revision": True}, {"profile_revision": 3},
                         {"profile_revision": 2, "episode_recipe": "unrecognized"},
                         {"episode_recipe": "serial"}, {"format": "film", "profile_revision": 2}):
            with self.subTest(metadata=metadata), self.assertRaises(ValueError):
                production_profiles.resolve_brief({"format": "micro-drama", **metadata})
        with self.assertRaises(ValueError):
            production_profiles.resolve_brief({"format": "micro-drama", "profile_revision": 2},
                                              {"profile_revision": 1})

    def test_legacy_microdrama_fingerprints_and_new_unit_adapter_input(self):
        fixture = context_fixtures.ProductionContextTests()
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        fixture.manifest["format"] = "micro-drama"
        fixture.write("production.json", json.dumps(fixture.manifest))
        unit = resolve_context(fixture.root, "ep001")
        self.assertEqual(unit.effective_sha256, "921da784a8ea70eec0d41dcff70b44d821fcbea114daeb641f25d224053ab35b")
        self.assertEqual(resolve_production_context(fixture.root).effective_sha256,
                         "22c5b86466f4afff2047f51b12b43d4b71e8d1a96751fd6efcb68b027f47c930")
        fixture.write("project.md", "---\nprofile_revision: 2\n---\nA reunion that resolves.\n")
        payload = context_fingerprint_payload(resolve_context(fixture.root, "ep001"))
        self.assertEqual(payload["profile"]["revision"], 2)
        self.assertEqual(payload["effective_settings"]["delivery"], {})

    def test_ordinary_two_shot_registers_without_a_preset_or_specialist_plan(self):
        fixture = request_fixtures.PrepareRequestTests()
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        (fixture.root / "project.md").write_text("---\napproval_mode: approve_for_me\n---\nA quiet observation.\n")
        (fixture.root / fixture.prompt).write_text(
            "A sustained two-shot of two clocks. The left pendulum stops as the right continues.\n"
        )
        studio_project.init_studio(fixture.root)
        args = fixture.argv()
        while "--ref" in args:
            index = args.index("--ref")
            del args[index:index + 2]
        command = [sys.executable, str(ROOT / ".agents/scripts/prepare_request.py"), *args,
                   "--schema-version", "2", "--capabilities", "capabilities/seedance-2-5.json", "--write", "--register"]
        run = subprocess.run(command, capture_output=True, text=True, check=False)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        tasks = json.loads((fixture.root / "task_ids.json").read_text())["tasks"]
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["submission_status"], "prepared")
        self.assertIs(tasks[0]["params"]["draft"], True)
        self.assertEqual(tasks[0]["params"]["resolution"], "480p")

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "media inspection needs ffmpeg")
    def test_shot_selection_and_reference_preflight_require_each_declared_event(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            folder = root / "scenes/scene-01/shot-010"
            folder.mkdir(parents=True)
            (folder / "shot.md").write_text("---\ncritical_events:\n  Token sticks: picture\n"
                                             "  Fourth clink: sound\n---\n")
            artifact = folder / "take.mp4"
            subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=size=16x16:duration=4",
                            "-f", "lavfi", "-i", "sine=duration=3.5", "-c:v", "libx264", "-c:a", "aac",
                            str(artifact)], check=True)
            relative = artifact.relative_to(root).as_posix()
            digest = hashlib.sha256(artifact.read_bytes()).hexdigest()

            def verify(checks, valid, method="temporal playback, listening"):
                review = {"schema_version": 1, "artifact_path": relative, "artifact_sha256": digest,
                          "status": "pass", "inspection_method": method, "coverage": "whole take",
                          "checks": checks, "observations": ["inspected"], "limitations": [],
                          "recommendation": "select"}
                content = json.dumps(review).encode()
                (root / "review.json").write_bytes(content)
                self.assertEqual(not validate_request.candidate_review_findings(root, review, relative, digest),
                                 valid)
                args = root, "review.json", hashlib.sha256(content).hexdigest(), relative, digest
                if valid:
                    self.assertEqual(selection_service.validated_review(*args), review)
                else:
                    with self.assertRaises(selection_service.SelectionError):
                        selection_service.validated_review(*args)
            visual = {"criterion": "Token sticks", "status": "pass", "evidence": "Held on rim",
                      "observed_at_s": 2.2, "perception": "picture"}
            sound = {"criterion": "Fourth clink", "status": "pass", "evidence": "Heard on contact",
                     "observed_at_s": 3, "perception": "sound"}
            verify([visual, sound], True)
            verify([visual, sound], False, method="visual-only playback")
            verify([visual, sound], False, method="temporal playback without listening")
            verify([{**visual, "observed_at_s": 4}, sound], False)
            verify([visual, {**sound, "observed_at_s": 3.8}], False)
            verify([visual, {**sound, "status": "incomplete"}], False)
            verify([visual, {**sound, "perception": "picture"}], False)
            verify([{**visual, "status": "fail", "evidence": "Remained on table"}, sound], False)
            verify([{"criterion": "Picture and story", "status": "pass", "evidence": "Looks good"}], False)
            verify([visual, visual, sound], False)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "media inspection needs ffmpeg")
    def test_matroska_event_cannot_outlive_its_stream_when_header_duration_is_absent(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            scene = root / "scenes/scene-01/shot-010"
            scene.mkdir(parents=True)
            video = scene / "take.mkv"
            subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=size=16x16:duration=4",
                            "-f", "lavfi", "-i", "sine=duration=1", "-c:v", "libx264", "-c:a", "aac",
                            str(video)], check=True)
            (scene / "shot.md").write_text("---\ncritical_events:\n  Clink: sound\n---\n")
            relative = video.relative_to(root).as_posix()
            check = {"criterion": "Clink", "status": "pass", "evidence": "Audible strike", "perception": "sound"}
            for observed, valid in ((0.5, True), (3, False)):
                with self.subTest(observed=observed):
                    findings = validate_request.critical_event_findings(
                        root, relative, [{**check, "observed_at_s": observed}], "temporal playback, listening",
                    )
                    self.assertEqual(not findings, valid)

    def test_legacy_draft_status_requires_a_review_when_shot_declares_events(self):
        fixture = request_fixtures.PrepareRequestTests()
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        fixture.register_draft()
        self.assertEqual(fixture.run_cli(fixture.promotion_argv())[0], 0)
        shot = (fixture.root / fixture.prompt).with_name("shot.md")
        for declaration in ("{Ribbon caught: picture}", "[Ribbon caught]"):
            shot.write_text(f"---\ncritical_events: {declaration}\n---\n")
            code, result = fixture.run_cli(fixture.promotion_argv())
            self.assertEqual(code, 1, result)
            self.assertIn("seedance.draft_promotion_source", fixture.promotion_rules(result))

        fixture.register_draft(extensions={})
        self.assertEqual(fixture.run_cli(fixture.promotion_argv())[0], 1)

    def test_legacy_reference_requires_a_decision_when_its_take_declares_events(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            folder = root / "scenes/scene-01/shot-010"
            folder.mkdir(parents=True)
            media = folder / "take.mp4"
            media.write_bytes(b"selected legacy take")
            shot = folder / "shot.md"
            ref = {"path": media.relative_to(root).as_posix(), "sha256": hashlib.sha256(media.read_bytes()).hexdigest(),
                   "role": "reference_video", "binding": "@Video 1", "approval_evidence": {
                       "field": "selected_variant", "manifest": shot.relative_to(root).as_posix(),
                   }}
            for extra, valid in (("", True), ("critical_events: {Ribbon caught: picture}\n", False)):
                shot.write_text(f"---\nselected_variant: take.mp4\n{extra}---\n")
                findings = validate_request.reference_findings(root, [ref], "@Video 1")
                self.assertEqual(not findings, valid)
