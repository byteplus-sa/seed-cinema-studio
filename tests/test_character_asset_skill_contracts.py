import hashlib
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".agents/skills"
NAMES = ("seedream-character-sheet", "seedream-character-outfit", "prompt-review")
VIDEO_CHECKLIST = "references/checklist-seedance-character-sheet.md"
sys.path.insert(0, str(ROOT / ".agents/scripts"))

import validate_workspace


def read(name, relative="SKILL.md"):
    return (SKILLS / name / relative).read_text()


def normalized(name, relative="SKILL.md"):
    return " ".join(read(name, relative).split())


class CharacterAssetSkillContractsTests(unittest.TestCase):
    """Verify instruction contracts; these tests do not measure generated media."""

    def test_metadata_remains_valid_and_aliases_keep_one_canonical_bundle(self):
        for name in NAMES:
            with self.subTest(skill=name):
                entry = SKILLS / name / "SKILL.md"
                metadata, errors = validate_workspace.validate_skill(entry)
                self.assertEqual(errors, [])
                if name != "prompt-review":
                    self.assertLessEqual(len(metadata["description"]), 200)
                self.assertLess(len(entry.read_text().splitlines()), 500)
                self.assertNotRegex(metadata["description"], r": |[<>]|TODO")
                alias = ROOT / ".claude/skills" / name
                self.assertTrue(alias.is_symlink())
                self.assertEqual(alias.resolve(), entry.parent.resolve())

    def test_still_template_resolves_medium_and_views_instead_of_imposing_photography(self):
        text = read("seedream-character-sheet")
        template = text.split("## Standard prompt template", 1)[1].split(
            "## Worked example:", 1
        )[0]
        for forbidden in (
            "Documentary editorial portrait photography",
            "visible skin pores",
            "no side profile",
            "no 3/4 view",
            "no CGI sheen",
            "Three-panel sheet only",
        ):
            with self.subTest(forbidden=forbidden):
                self.assertNotIn(forbidden, template)
        for concept in ("Selected medium", "selected anatomy", "selected view count"):
            self.assertIn(concept.lower(), template.lower())
        self.assertIn("explicitly photographic brief", text)

    def test_medium_branches_and_missing_style_behavior_are_explicit(self):
        text = normalized("seedream-character-sheet")
        for concept in (
            "Photographic", "Painterly / painted 3D", "Cel-shaded / drawn 2D",
            "Stop-motion / crafted", "Custom", "do not silently select photorealism",
            "Matte skin and anti-CGI wording are not universal",
            "do not correct four-finger cartoons or nonhuman designs",
        ):
            with self.subTest(concept=concept):
                self.assertIn(concept, text)
        self.assertIn("Video turnarounds and performance cards use", text)
        self.assertIn("This leaf writes prompts only", text)

    def test_author_and_reviewer_both_honor_requested_extra_views(self):
        author = normalized("seedream-character-sheet")
        review = normalized("prompt-review", "references/checklist-seedream-elements.md")
        self.assertIn("default to a **three-panel** layout", author)
        self.assertIn("override the default throughout Subject, Composition and Constraints", author)
        self.assertIn("explicit custom count, order and angles override", author)
        self.assertIn("do not forbid requested profiles/three-quarter views", author)
        self.assertIn("An explicitly selected count, order or angle overrides", review)
        self.assertNotIn("**Three panels only.** No extra panels.", review)
        self.assertIn("gaze and head direction follow each selected view", author)

    def test_outfit_inherits_parent_anatomy_medium_background_and_coverage(self):
        author = normalized("seedream-character-outfit")
        qa = normalized("seedream-character-outfit", "references/outfit-qa.md")
        for concept in (
            "rendering medium, anatomy and selected view plan",
            "do not assume three panels, 16:9 or gray",
            "parent's approved finger count",
            "Missing parent evidence stays unresolved",
            "including approved profiles or extra views",
        ):
            with self.subTest(concept=concept):
                self.assertIn(concept, author)
        self.assertNotIn("empty hands with five fingers each", author)
        self.assertNotIn("Empty, five fingers each", qa)
        self.assertIn("gray and three views are not universal gates", qa)
        self.assertIn("no correction of stylized anatomy", qa)

    def test_outfit_delta_preserves_unchanged_garments_and_photo_role_boundaries(self):
        author = normalized("seedream-character-outfit")
        patterns = normalized("seedream-character-outfit", "references/outfit-prompt-patterns.md")
        self.assertIn("only the original outfit items explicitly replaced or removed", author)
        self.assertIn("Preserve unchanged garments and accessories", author)
        self.assertIn("rendering medium and layout authority", patterns)
        self.assertIn("clothing design, not photographic skin or shading", patterns)
        self.assertIn("Record in `element.md`", patterns)
        self.assertNotIn("`character.md`", patterns)
        self.assertIn("the parent's floor/background", patterns)
        for protected_scope in ("handheld or operated props", "scene-variant wearables",
                                "face, hair, age or body"):
            self.assertIn(protected_scope, author)

    def test_reviewer_matches_static_parent_and_current_selection_manifest(self):
        text = normalized("prompt-review", "references/checklist-seedream-elements.md")
        for concept in (
            "## Seedream outfit variant",
            "actual approved parent's medium, anatomy and view plan",
            "four-finger designs, white backgrounds",
            "unchanged clothing",
            "`element.md`",
            "not to inventing an initialized project or approval for a prompt-only request",
        ):
            with self.subTest(concept=concept):
                self.assertIn(concept, text)
        self.assertNotIn("`character.md`", text)

    def test_video_checklist_is_local_and_routed_by_explicit_intent(self):
        checklist = SKILLS / "prompt-review" / VIDEO_CHECKLIST
        self.assertTrue(checklist.is_file())
        self.assertLess(len(checklist.read_text().splitlines()), 150)
        for relative in ("SKILL.md", "references/review-checklists.md"):
            text = read("prompt-review", relative)
            self.assertIn(checklist.name, text)
        text = normalized("prompt-review", VIDEO_CHECKLIST)
        self.assertIn("filename alone does not select", text)
        self.assertIn("applicable exact model/operation checks", text)
        self.assertIn("default inline preflight", text)
        self.assertIn("This checklist never inspects or approves generated media", text)

    def test_geometric_turns_and_auditions_have_distinct_rule_applicability(self):
        text = normalized("prompt-review", VIDEO_CHECKLIST)
        for concept in (
            "Pure geometric turnaround",
            "Performance-card audition",
            "`narrative.observable_event`",
            "`acting.plan_bound` as `not_applicable`",
            "Do not add inapplicable IDs to `--required-rule`",
            "Apply `acting.plan_bound` to authored or revised audition/performance segments",
            "Silence or a static camera alone does not exempt a performance",
        ):
            with self.subTest(concept=concept):
                self.assertIn(concept, text)
        universal = normalized("prompt-review", "references/review-checklists.md")
        self.assertIn("Pure geometric video turnarounds are also not_applicable", universal)

    def test_video_review_checks_roles_state_and_evidence_without_runtime_claims(self):
        text = normalized("prompt-review", VIDEO_CHECKLIST)
        for concept in (
            "Unknown rear or occluded surfaces remain provisional",
            "Appearance, performance/mannerisms and voice are assigned separately",
            "reindexing the remaining images",
            "Select one intended state",
            "Bare 480p does not establish `draft: true`",
            "Current image-only canon fields cannot select MP4",
            "Actual playback/listening and artifact selection remain caller-owned",
        ):
            with self.subTest(concept=concept):
                self.assertIn(concept, text)

    def test_evaluations_cover_each_approved_change_without_claiming_observed_results(self):
        expected_ids = {
            "seedream-character-sheet": set(range(1, 10)),
            "seedream-character-outfit": set(range(1, 11)),
            "prompt-review": set(range(1, 9)),
        }
        for name, identifiers in expected_ids.items():
            path = SKILLS / name / "evals/evals.json"
            with self.subTest(skill=name):
                self.assertEqual(json.loads(path.read_text())["skill_name"], name)
                cases = validate_workspace.load_evaluations(path)
                self.assertEqual({case["id"] for case in cases}, identifiers)
                for case in cases:
                    self.assertTrue(case["expected_output"])
                    self.assertEqual(case["files"], [])
                    if name == "prompt-review" or case["id"] >= (3 if name.endswith("sheet") else 6):
                        self.assertGreaterEqual(len(case["assertions"]), 3)
                    self.assertNotIn("observed_decisions", case)

    def test_disclosure_fixture_lists_the_new_local_checklist_and_current_sizes(self):
        data = json.loads((ROOT / "tests/fixtures/prompt_disclosure_inventory.json").read_text())
        entry = next(item for item in data["skills"] if item["skill"] == "prompt-review")
        path = SKILLS / "prompt-review/SKILL.md"
        self.assertIn(f".agents/skills/prompt-review/{VIDEO_CHECKLIST}", entry["references"])
        self.assertEqual(entry["entry_bytes"], len(path.read_bytes()))
        self.assertEqual(entry["after_lines"], len(path.read_text().splitlines()))
        self.assertEqual(entry["representative_path"]["loaded_bytes"], sum(
            len((ROOT / item).read_bytes()) for item in entry["representative_path"]["files"]
        ))

    def test_updated_metadata_and_hashes_are_consistent(self):
        catalog = json.loads((ROOT / ".agents/catalog/skills.json").read_text())["skills"]
        lock = json.loads((ROOT / "skills-lock.json").read_text())["skills"]
        integrity = json.loads((ROOT / ".agents/catalog/integrity.json").read_text())["files"]
        readme = (ROOT / "README.md").read_text()
        for name in NAMES:
            entry = SKILLS / name / "SKILL.md"
            with self.subTest(skill=name):
                metadata, _ = validate_workspace.validate_skill(entry)
                self.assertEqual(catalog[name]["description"], metadata["description"])
                self.assertEqual(lock[name]["computedHash"],
                                 hashlib.sha256(entry.read_bytes()).hexdigest())
                self.assertEqual(readme.count(f'| **{name}** | {catalog[name]["readme_summary"]} |'), 1)
                for path in (SKILLS / name).rglob("*"):
                    if path.is_file() and "__pycache__" not in path.parts and path.name != ".DS_Store":
                        self.assertEqual(integrity[path.relative_to(ROOT).as_posix()],
                                         hashlib.sha256(path.read_bytes()).hexdigest(), str(path))


if __name__ == "__main__":
    unittest.main()
