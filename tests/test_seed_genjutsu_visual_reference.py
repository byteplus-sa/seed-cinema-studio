import hashlib
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / ".agents/skills/seed-genjutsu"
GUIDE = BUNDLE / "references/visual-reference.md"
sys.path.insert(0, str(ROOT / ".agents/scripts"))

from validate_workspace import load_evaluations

CONTRACTS = {
    "Policy": (
        r"restyle.{0,100}motion-recast",
        r"scene_image: on",
        r"absent.{0,80}default-on",
        r"explicit.{0,80}off.{0,100}words-only.{0,100}no-image-generation.{0,100}wins",
        r"missing user image.{0,80}not.{0,40}opt-out",
        r"invalid.{0,80}unresolved",
        r"default-on is not authorization",
        r"scene-image.md",
    ),
    "Inputs And Lineage": (
        r"image1.{0,100}actual unmodified full source frame",
        r"image2.{0,100}optional supplied references",
        r"style.{0,80}identity.{0,80}scene",
        r"measured timestamp",
        r"source_sha256",
        r"frame_sha256",
        r"frame_index",
        r"pts.{0,80}time_base",
        r"board-origin crops.{0,80}forbidden",
        r"no supplied reference.{0,100}approved brief",
        r"never invent.{0,80}unclear targets",
        r"canon locks",
    ),
    "Capability Gate": (
        r"dola-seedream-5-5-261028",
        r"preserve explicit conflicting.{0,80}pins",
        r"selected exact downstream.{0,80}pin",
        r"full simultaneous.{0,80}combination before.{0,100}dependent",
        r"exact model.{0,80}operation.{0,80}transport.{0,80}schema revision",
        r"1 \+ n.{0,80}images",
        r"frame-only synthesis",
        r"one original video.{0,80}n \+ 1.{0,80}images",
        r"conditional.{0,80}modality",
        r"native draft.{0,80}promotion",
        r"unknown.{0,80}unsupported.{0,80}unresolved",
        r"no silent downgrade.{0,80}implicit off",
    ),
    "Still Prompts": (
        r"exactly one full-scene still",
        r"image1.{0,100}source frame",
        r"image2.{0,100}declared roles",
        r"restyle.{0,100}identities.{0,100}layout.{0,100}place",
        r"style references.{0,100}people.{0,100}composition",
        r"motion.{0,100}per-subject target mappings",
        r"target anatomy.{0,100}donor",
        r"contacts.{0,100}occlusions",
        r"donor identity.{0,100}scenery.{0,100}replaced",
    ),
    "Downstream Authority": (
        r"@video1.{0,100}original video.{0,100}timing.{0,100}motion.{0,100}camera",
        r"supplied references.{0,80}@image1\.\.n",
        r"generated.{0,80}@imagen\+1",
        r"no supplied refs.{0,80}@image1",
        r"raw source frame.{0,80}not automatically included",
        r"never.{0,80}first_frame.{0,80}editing master.{0,80}mask.{0,80}motion authority",
        r"audio.{0,80}unchanged",
    ),
    "Handoff And Selection": (
        r"two prompts.{0,80}pending scene",
        r"no uploads.{0,80}extraction.{0,80}generation",
        r"caller owns.{0,80}authorization.{0,80}review.{0,80}registration",
        r"production-policy.md",
        r"reuse.{0,80}matching selected still",
        r"mode.{0,100}source.{0,100}frame.{0,100}timestamp",
        r"brief.{0,100}mappings.{0,100}refs.{0,100}roles.{0,100}order",
        r"prompt.{0,100}params.{0,100}model.{0,100}operation.{0,100}transport",
        r"evidence.{0,100}output hash.{0,100}selection",
        r"changes invalidate downstream.{0,100}requests.{0,100}reviews.{0,100}decisions",
        r"retain history",
    ),
}


def visual_contract_errors(document: object) -> list[str]:
    if not isinstance(document, str) or not document.strip():
        return ["missing visual-reference contract"]
    errors = []
    for heading, patterns in CONTRACTS.items():
        sections = re.findall(
            rf"(?ms)^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", document,
        )
        if len(sections) != 1:
            errors.append(heading)
            continue
        section = " ".join(sections[0].lower().split())
        if any(re.search(pattern, section) is None for pattern in patterns):
            errors.append(heading)
    return errors


class SeedGenjutsuVisualReferenceTests(unittest.TestCase):
    def test_discovered_scene_image_evals_use_current_default_and_explicit_off_semantics(self):
        cases = {
            case["id"]: case for case in load_evaluations(BUNDLE / "evals/evals.json")
        }
        for identifier in ("scene-image-default", "scene-image-off"):
            case = cases[identifier]
            with self.subTest(case=identifier):
                for text in (case["expected_output"], " ".join(case["assertions"])):
                    normalized = text.lower()
                    self.assertIn("default-on", normalized)
                    self.assertNotIn("on only for the character-class", normalized)
                    self.assertNotIn("other swap classes and modes retain", normalized)
                    self.assertNotIn("scene_image is not a family-wide or mode-wide", normalized)
                self.assertIn("no media or generation", " ".join(case["assertions"]).lower())
        enabled = cases["scene-image-default"]
        self.assertIn(
            "For this character-class object swap, absent scene_image means on",
            " ".join(enabled["assertions"]),
        )
        for text in (enabled["expected_output"], " ".join(enabled["assertions"])):
            self.assertNotIn("motion-recast", text.lower())
            self.assertNotIn("restyle", text.lower())
        disabled = cases["scene-image-off"]
        for text in (disabled["expected_output"], " ".join(disabled["assertions"])):
            self.assertIn("motion-recast", text.lower())
            self.assertIn("restyle", text.lower())
        self.assertIn("without a still stage or pending scene slot", disabled["expected_output"])
        self.assertIn(
            "Outfit, product, prop/object and location swaps remain unchanged",
            " ".join(disabled["assertions"]),
        )
        self.assertIn("Explicit user off wins", disabled["expected_output"])

    def test_superseded_scene_image_evidence_is_preserved_outside_current_evals(self):
        path = ROOT / "tests/fixtures/seed_genjutsu_scene_image_history.json"
        history = json.loads(path.read_text())
        historical_cases = history["superseded_evals"]
        self.assertEqual(
            hashlib.sha256(json.dumps(historical_cases, sort_keys=True).encode()).hexdigest(),
            "3fc01d4d5995d1cead0f4390fa6691d9aec9b25295b55d4cd7a16e6f37265481",
        )
        self.assertEqual(history["source_commit"], "5b59a9d941af277171354d2f8110e2acb61128bb")
        self.assertEqual(
            history["source_sha256"],
            "cfa05e4785030b8b8298d31f754942a7959b59d4446268ecff81485f1e043b53",
        )
        self.assertEqual(history["source_path"], ".agents/skills/seed-genjutsu/evals/evals.json")
        self.assertNotIn("evals", history)
        with self.assertRaisesRegex(TypeError, "Expected an evals list"):
            load_evaluations(path)
        current_cases = {
            case["id"]: case for case in load_evaluations(ROOT / history["source_path"])
        }
        self.assertEqual(
            {case["id"] for case in historical_cases},
            {"scene-image-default", "scene-image-off"},
        )
        for historical in historical_cases:
            with self.subTest(case=historical["id"]):
                current = current_cases[historical["id"]]
                self.assertEqual(current["prompt"], historical["prompt"])
                self.assertNotEqual(current["assertions"], historical["assertions"])

    def test_template_factory_historical_evals_remain_byte_identical(self):
        path = ROOT / ".agents/skills/template-factory/evals/evals.json"
        self.assertEqual(
            hashlib.sha256(path.read_bytes()).hexdigest(),
            "d12930fb59cd00f314f913a2a6d0d9b054e94206135bd39b7dce649b236ce426",
        )

    def test_default_two_stage_contract_covers_zero_and_multiple_reference_inputs(self):
        self.assertTrue(GUIDE.is_file(), "Missing restyle/motion visual-reference guide")
        self.assertEqual(visual_contract_errors(GUIDE.read_text()), [])

    def test_empty_malformed_and_duplicate_sections_fail_closed(self):
        malformed_documents: tuple[object, ...] = (None, {}, [], "", " ", "## Policy\nscene_image: on")
        for document in malformed_documents:
            with self.subTest(document=document):
                self.assertTrue(visual_contract_errors(document))
        self.assertTrue(GUIDE.is_file())
        self.assertIn("Policy", visual_contract_errors(GUIDE.read_text() + "\n## Policy\n"))

    def test_removing_any_required_safety_branch_is_detected(self):
        self.assertTrue(GUIDE.is_file())
        document = GUIDE.read_text()
        self.assertEqual(visual_contract_errors(document), [])
        for heading, patterns in CONTRACTS.items():
            section = re.search(
                rf"(?ms)^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", document,
            )
            if section is None:
                self.fail(f"Missing contract section: {heading}")
            normalized = " ".join(section.group(1).lower().split())
            for pattern in patterns:
                with self.subTest(heading=heading, pattern=pattern):
                    changed, count = re.subn(pattern, "", normalized)
                    self.assertGreaterEqual(count, 1)

                    def replace_section(match: re.Match[str], text: str = changed) -> str:
                        return match.group(1) + text + "\n"

                    replacement = re.sub(
                        rf"(?ms)(^## {re.escape(heading)}\n).*?(?=^## |\Z)",
                        replace_section,
                        document, count=1,
                    )
                    self.assertIn(heading, visual_contract_errors(replacement))

    def test_modes_grammars_and_qa_reach_new_contract_without_leaf_execution(self):
        for relative in (
            "SKILL.md", "references/restyle.md", "references/motion-recast.md",
            "references/restyle-grammar.md", "references/recast-grammar.md",
            "references/restyle-qa.md", "references/guards-and-failures.md",
            "references/multi-subject-mapping.md",
        ):
            with self.subTest(relative=relative):
                self.assertIn("visual-reference.md", (BUNDLE / relative).read_text())
        self.assertFalse((BUNDLE / "scripts").exists())
        for path in BUNDLE.rglob("*.md"):
            text = " ".join(path.read_text().lower().split())
            with self.subTest(path=path):
                self.assertNotRegex(
                    text, r"(?:load|invoke|call) `(?:seedream-prompt|seedream-edit|seed-genjutsu)`",
                )
                self.assertNotRegex(
                    text, r"other swap classes and modes remain unchanged|"
                    r"motion-recast and restyle, remain unchanged",
                )
        for name in ("restyle-grammar", "recast-grammar"):
            grammar = (BUNDLE / "references" / f"{name}.md").read_text()
            self.assertIn("### Scene image on (default)", grammar)
            self.assertIn("### Scene image off (explicit)", grammar)
            self.assertIn("@ImageN+1", grammar)
            self.assertIn("first_frame", grammar)

    def test_callers_route_and_review_both_stages_without_new_lifecycle(self):
        for relative in (
            ".agents/contracts/routing.md",
            ".agents/skills/seedance-prompt/references/video-editing.md",
            ".agents/skills/template-factory/SKILL.md",
            ".agents/skills/prompt-review/references/checklist-seedance-edits.md",
            ".agents/skills/prompt-review/references/checklist-seedream.md",
        ):
            with self.subTest(relative=relative):
                text = (ROOT / relative).read_text()
                self.assertIn("visual-reference.md", text)
                self.assertIn("restyle", text.lower())
                self.assertIn("motion", text.lower())
        factory = (ROOT / ".agents/skills/template-factory/SKILL.md").read_text()
        self.assertIn("two-stage", factory)
        self.assertIn("scene-image.md", factory)
        review = (ROOT / ".agents/skills/prompt-review/references/checklist-seedance-edits.md")
        self.assertIn("N + 1", review.read_text())
        self.assertIn("frame-only", review.read_text())

    def test_caller_visual_order_does_not_override_character_reserved_scene_slot(self):
        factory = (ROOT / ".agents/skills/template-factory/SKILL.md").read_text()
        direct = factory.split("**Direct video reference.**", 1)[1].split(
            "**Storyboard.**", 1,
        )[0]
        self.assertIn("For restyle/motion", direct)
        self.assertIn("Character bindings", direct)
        ui = (BUNDLE / "agents/openai.yaml").read_text()
        self.assertIn("For restyle/motion, downstream", ui)

    def test_evals_cover_realistic_success_failure_and_state_dependent_cases(self):
        path = BUNDLE / "evals/visual-reference.json"
        self.assertTrue(path.is_file())
        document = json.loads(path.read_text())
        self.assertEqual(document["skill_name"], "seed-genjutsu")
        cases = document["evals"]
        self.assertEqual(len({case["id"] for case in cases}), len(cases))
        required = {
            "no-refs", "one-ref", "multi-refs", "off", "words-only", "no-generation",
            "missing", "malformed", "unsupported", "model-conflict", "reuse",
            "stale", "boards", "canon", "anatomy",
        }
        for mode in ("restyle", "motion-recast"):
            with self.subTest(mode=mode):
                self.assertTrue(required <= {
                    case["scenario"] for case in cases if case["mode"] == mode
                })
        for case in cases:
            with self.subTest(case=case["id"]):
                self.assertEqual(case["files"], [])
                self.assertTrue(case["prompt"].strip())
                self.assertTrue(case["expected_output"].strip())
                self.assertGreaterEqual(len(case["assertions"]), 3)
                self.assertIn("no media or generation", " ".join(case["assertions"]).lower())
                self.assertNotRegex(json.dumps(case), r"https?://|file://|/Users/|/home/")


if __name__ == "__main__":
    unittest.main()
