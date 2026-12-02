import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / ".agents/skills/seed-genjutsu"
GUIDE = BUNDLE / "references/scene-image.md"
CONTRACTS = {
    "Policy": (
        r"character-class object swaps only",
        r"scene_image: on",
        r"absent.{0,80}default-on",
        r"explicit user off wins",
        r"outfit.{0,100}product.{0,100}prop.{0,100}location",
        r"motion-recast.{0,100}restyle.{0,100}visual-reference",
        r"never this.{0,100}identity-first character recipe",
        r"invalid.{0,80}unresolved",
        r"default-on is not authorization",
    ),
    "Inputs And Lineage": (
        r"image1.{0,100}approved individual character view",
        r"image2.{0,100}actual unmodified source frame",
        r"measured timestamp",
        r"source_sha256",
        r"frame_sha256",
        r"frame_index",
        r"time_base",
        r"board-origin crops.{0,100}forbidden",
        r"missing.{0,100}unresolved",
    ),
    "Capability Gate": (
        r"dola-seedream-5-5-261028",
        r"full simultaneous.{0,80}combination",
        r"before.{0,100}dependent generation",
        r"exact model.{0,100}operation.{0,100}transport.{0,100}schema",
        r"two.{0,60}images.{0,80}one.{0,60}still",
        r"one.{0,60}video.{0,80}two.{0,60}images",
        r"native draft.{0,80}promotion",
        r"unknown support.{0,80}unresolved",
        r"seedream.{0,80}availability.{0,100}unresolved",
        r"no silent downgrade.{0,100}skip",
        r"no acr.{0,80}kyc.{0,80}access prechecks",
    ),
    "Still Prompt": (
        r"exactly one still",
        r"image1.{0,120}identity",
        r"image2.{0,120}original scene",
        r"camera.{0,100}placement.{0,100}pose.{0,100}contacts.{0,100}occlusions",
        r"unrelated content",
        r"target body proportions and clothing win",
        r"keep source clothing",
        r"source silhouette",
    ),
    "Downstream Authority": (
        r"@video1.{0,120}sole editing master",
        r"@video1.{0,120}motion.{0,100}camera.{0,100}timing",
        r"@image1.{0,120}identity",
        r"@image2.{0,120}scene appearance only",
        r"never.{0,100}first_frame.{0,100}mask.{0,100}editing master",
        r"original source video",
        r"audio.{0,80}unchanged",
    ),
    "Handoff And Selection": (
        r"prompt-only.{0,100}two-stage prompt handoff",
        r"pending scene slot",
        r"no uploads.{0,100}generation",
        r"caller.{0,100}selection",
        r"reuse.{0,100}matching selected scene",
        r"source.{0,160}timestamp.{0,160}character",
        r"brief.{0,160}clothing.{0,160}model",
        r"changes invalidate downstream decisions",
        r"retain history",
    ),
}


def scene_contract_errors(document: object) -> list[str]:
    if not isinstance(document, str) or not document.strip():
        return ["missing scene-image contract"]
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


class SeedGenjutsuSceneImageTests(unittest.TestCase):
    def test_scene_image_contract_covers_success_off_missing_and_unsupported_paths(self):
        self.assertTrue(GUIDE.is_file(), "Missing same-bundle scene-image guide")
        self.assertEqual(scene_contract_errors(GUIDE.read_text()), [])

    def test_empty_malformed_and_duplicate_contract_sections_are_rejected(self):
        malformed_documents: tuple[object, ...] = (None, {}, [], "", " ", "## Policy\nscene_image: on")
        for document in malformed_documents:
            with self.subTest(document=document):
                self.assertTrue(scene_contract_errors(document))
        self.assertTrue(GUIDE.is_file())
        document = GUIDE.read_text()
        self.assertIn("Policy", scene_contract_errors(document + "\n## Policy\n"))

    def test_removing_each_required_safety_branch_is_rejected(self):
        self.assertTrue(GUIDE.is_file())
        document = GUIDE.read_text()
        self.assertEqual(scene_contract_errors(document), [])
        for heading, patterns in CONTRACTS.items():
            for pattern in patterns:
                with self.subTest(heading=heading, pattern=pattern):
                    section = re.search(
                        rf"(?ms)^## {re.escape(heading)}\n(.*?)(?=^## |\Z)",
                        document,
                    )
                    if section is None:
                        self.fail(f"Missing contract section: {heading}")
                    normalized = " ".join(section.group(1).lower().split())
                    changed, count = re.subn(pattern, "", normalized)
                    self.assertGreaterEqual(count, 1)

                    def replace_section(match: re.Match[str], text: str = changed) -> str:
                        return match.group(1) + text + "\n"

                    replacement = re.sub(
                        rf"(?ms)(^## {re.escape(heading)}\n).*?(?=^## |\Z)",
                        replace_section,
                        document,
                        count=1,
                    )
                    self.assertIn(heading, scene_contract_errors(replacement))

    def test_entrypoint_mode_and_routes_link_the_default_without_sibling_execution(self):
        for relative in ("SKILL.md", "references/object-swap.md", "references/swap-contract.md",
                         "references/swap-templates.md", "references/swap-qa.md"):
            with self.subTest(relative=relative):
                self.assertIn("scene-image.md", (BUNDLE / relative).read_text())
        entry = (BUNDLE / "SKILL.md").read_text().lower()
        self.assertIn("default-on", entry)
        self.assertIn("character-class", entry)
        self.assertIn("caller", entry)
        self.assertFalse((BUNDLE / "scripts").exists())
        for path in BUNDLE.rglob("*.md"):
            with self.subTest(path=path):
                self.assertNotRegex(
                    path.read_text(),
                    r"(?i)(?:load|invoke|call) `(?:seedream-prompt|seedream-edit|seed-genjutsu)`",
                )
        for relative in (".agents/contracts/routing.md",
                         ".agents/skills/seedance-prompt/references/video-editing.md",
                         ".agents/skills/prompt-review/references/checklist-seedance-edits.md"):
            with self.subTest(route=relative):
                text = (ROOT / relative).read_text()
                self.assertIn("scene-image.md", text)
                self.assertIn("character", text.lower())

    def test_character_templates_separate_scene_on_from_direct_off_roles(self):
        text = (BUNDLE / "references/swap-templates.md").read_text()
        character = text.split("## Character swap\n", 1)[1].split(
            "\n## Prop or object swap", 1,
        )[0]
        self.assertIn("### Scene image on (default)", character)
        self.assertIn("### Scene image off (explicit)", character)
        enabled, disabled = character.split("### Scene image off (explicit)", 1)
        enabled = " ".join(enabled.lower().split())
        for pattern in (
            r"@video1.{0,120}sole editing master",
            r"@image1.{0,100}identity",
            r"@image2.{0,100}scene appearance only",
            r"never.{0,100}first_frame.{0,100}mask",
        ):
            self.assertRegex(enabled, pattern)
        self.assertNotRegex(enabled, r"@image\s*2\s*\(full")
        self.assertIn("@Image 2 (full", disabled)
        self.assertIn("keep source clothing", character.lower())

    def test_evals_append_portable_default_on_off_missing_unsupported_and_reuse_cases(self):
        cases = json.loads((BUNDLE / "evals/evals.json").read_text())["evals"]
        selected = [case for case in cases if case.get("category") == "scene-image"]
        self.assertGreaterEqual(len(selected), 3)
        self.assertTrue(
            {"default", "on", "off", "missing", "unsupported", "reuse", "boards"}
            <= {case.get("scenario") for case in selected},
        )
        for case in selected:
            with self.subTest(case=case["id"]):
                self.assertEqual(case["files"], [])
                self.assertTrue(case["prompt"].strip())
                self.assertTrue(case["expected_output"].strip())
                self.assertGreaterEqual(len(case["assertions"]), 3)
                self.assertIn("no media or generation", " ".join(case["assertions"]).lower())
                self.assertNotRegex(
                    json.dumps(case), r"https?://|file://|/Users/|/home/|[A-Za-z]:\\\\",
                )


if __name__ == "__main__":
    unittest.main()
