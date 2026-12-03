import hashlib
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".agents/skills"
BUNDLE = SKILLS / "seed-genjutsu"
MODES = ("object-swap", "motion-recast", "restyle")
RETIRED = tuple(f"seedance-{mode}" for mode in MODES)
REFERENCES = {
    "object-swap": ("swap-contract", "swap-templates", "swap-qa"),
    "motion-recast": (
        "recast-grammar", "multi-subject-mapping", "guards-and-failures",
        "audio-and-lipsync", "style-presets",
    ),
    "restyle": ("restyle-grammar", "restyle-qa", "style-catalog"),
}
EVAL_BASELINE = {
    "object-swap": (6, "fd433dddb107ea448574d1d5e2830a319dee39d19703f61332a75fc4afa534cf"),
    "motion-recast": (13, "7ea3a2dd36744ca38a16f537c2242646e1cf3230b07e5844038bfa033ed7cac3"),
    "restyle": (7, "0f0831a3575d3de6dbfc7f4781976a21db0f4de528a26cb8a440077607bc9df7"),
}
LAZY_EXAMPLES = (
    (
        "restyle-grammar", "restyle-example",
        "Worked example: terrace clip to claymation",
        "7ff5472cbcf28ff859ee2a7b87f120ce5aebafff21600d81a75e5bf7f71503e7",
    ),
    (
        "recast-grammar", "recast-example",
        "Worked example: two dancers, new cast, new location",
        "c5a3ae630cdcc64f0974bf63e76d65d3a1fd1c8469b082efefb8ed0a4eceb80e",
    ),
    (
        "swap-templates", "swap-example",
        "Worked example: hand-held can to product",
        "3ccf92be5886571cd947b1c006203d53a612ede876f4a872b740cbcc0d8eb712",
    ),
)
sys.path.insert(0, str(ROOT / ".agents/scripts"))

import sync_catalog
import validate_workspace


class SeedGenjutsuConsolidationTests(unittest.TestCase):
    def test_one_entrypoint_and_relative_alias_replace_all_three_bundles(self):
        metadata, findings = validate_workspace.validate_skill(BUNDLE / "SKILL.md")
        self.assertEqual(findings, [])
        self.assertEqual(metadata["name"], "seed-genjutsu")
        self.assertLess(len((BUNDLE / "SKILL.md").read_text().splitlines()), 150)
        alias = ROOT / ".claude/skills/seed-genjutsu"
        self.assertTrue(alias.is_symlink())
        self.assertEqual(str(alias.readlink()), "../../.agents/skills/seed-genjutsu")
        self.assertEqual(alias.resolve(), BUNDLE)
        self.assertEqual(list(BUNDLE.rglob("SKILL.md")), [BUNDLE / "SKILL.md"])
        self.assertEqual(list(BUNDLE.rglob("openai.yaml")), [BUNDLE / "agents/openai.yaml"])
        for name in RETIRED:
            for location in (SKILLS / name, ROOT / ".claude/skills" / name):
                with self.subTest(path=location):
                    self.assertFalse(location.exists())
                    self.assertFalse(location.is_symlink())

    def test_modes_and_flat_references_have_valid_local_links(self):
        expected = {f"{mode}.md" for mode in MODES}
        expected.update(f"{name}.md" for names in REFERENCES.values() for name in names)
        expected.update(f"{example}.md" for _, example, _, _ in LAZY_EXAMPLES)
        expected.add("scene-image.md")
        expected.add("visual-reference.md")
        self.assertEqual({path.name for path in (BUNDLE / "references").iterdir()}, expected)
        entry = (BUNDLE / "SKILL.md").read_text()
        for mode, names in REFERENCES.items():
            with self.subTest(mode=mode):
                self.assertIn(f"(references/{mode}.md)", entry)
                guide = (BUNDLE / "references" / f"{mode}.md").read_text()
                self.assertFalse(guide.startswith("---"))
                for name in names:
                    self.assertIn(f"({name}.md", guide)
        documents = list(BUNDLE.rglob("*.md"))
        portable = {
            str(path.relative_to(ROOT)) for path in ROOT.rglob("*")
            if path.is_file() and ".git" not in path.parts
        }
        self.assertEqual(validate_workspace.validate_links(ROOT, documents, portable), [])

    def test_worked_examples_are_optional_and_preserve_original_section_bytes(self):
        entry = (BUNDLE / "SKILL.md").read_text()
        for grammar, example, heading, expected_hash in LAZY_EXAMPLES:
            with self.subTest(example=example):
                source = (BUNDLE / "references" / f"{grammar}.md").read_text()
                self.assertEqual(source.count(f"## {heading}\n"), 1)
                anchor = heading.lower().replace(":", "").replace(",", "").replace(" ", "-")
                self.assertIn(f"(#{anchor})", source)
                section = source.split(f"## {heading}\n", 1)[1]
                self.assertIn("Optional:", section)
                self.assertIn(f"({example}.md)", section)
                self.assertNotIn("```", section)
                self.assertLess(len(section.splitlines()), 5)
                self.assertNotIn(f"{example}.md", entry)
                target = BUNDLE / "references" / f"{example}.md"
                self.assertTrue(target.is_file())
                self.assertEqual(hashlib.sha256(target.read_bytes()).hexdigest(), expected_hash)
                self.assertTrue(target.read_text().startswith(f"## {heading}\n"))

    def test_all_original_evals_survive_with_only_mode_prefixed_ids(self):
        path = BUNDLE / "evals/evals.json"
        document = json.loads(path.read_text())
        self.assertEqual(document["skill_name"], "seed-genjutsu")
        cases = validate_workspace.load_evaluations(path)
        self.assertGreaterEqual(len(cases), 29)
        self.assertEqual(len({case["id"] for case in cases}), len(cases))
        original_cases = cases[:26]
        self.assertTrue(all(case.get("category") == "scene-image" for case in cases[26:]))
        for mode, (count, expected_hash) in EVAL_BASELINE.items():
            selected = [
                {**case, "id": int(case["id"].removeprefix(f"{mode}-"))}
                for case in original_cases if case["id"].startswith(f"{mode}-")
            ]
            with self.subTest(mode=mode):
                self.assertEqual(len(selected), count)
                self.assertEqual(
                    hashlib.sha256(json.dumps(selected, sort_keys=True).encode()).hexdigest(),
                    expected_hash,
                )

    def test_catalog_lock_readme_and_ui_register_exactly_one_leaf(self):
        catalog = json.loads((ROOT / ".agents/catalog/skills.json").read_text())["skills"]
        lock = json.loads((ROOT / "skills-lock.json").read_text())["skills"]
        for registry in (catalog, lock):
            self.assertIn("seed-genjutsu", registry)
            self.assertFalse(set(RETIRED) & set(registry))
        self.assertEqual(catalog["seed-genjutsu"]["kind"], "leaf")
        self.assertEqual(catalog["seed-genjutsu"]["dependencies"], [])
        self.assertEqual(lock["seed-genjutsu"]["skillPath"], ".agents/skills/seed-genjutsu/SKILL.md")
        self.assertIn("6b82bdb", lock["seed-genjutsu"]["sourceNotes"])
        self.assertEqual(
            (ROOT / "README.md").read_text().count("| **seed-genjutsu** |"), 1,
        )
        ui = validate_workspace.YAML(typ="safe").load(
            (BUNDLE / "agents/openai.yaml").read_text(),
        )["interface"]
        self.assertIn("$seed-genjutsu", ui["default_prompt"])
        self.assertIn("prompt", ui["short_description"].lower())

    def test_callers_and_rule_owners_use_modes_without_retired_routes(self):
        pattern = re.compile(r"(?<![\w-])seedance-(?:object-swap|motion-recast|restyle)(?![\w-])")
        documents = [ROOT / "AGENTS.md", ROOT / "README.md"]
        documents += list((ROOT / ".agents/contracts").glob("*.md"))
        documents += list(SKILLS.rglob("*.md"))
        for path in documents:
            with self.subTest(path=path):
                self.assertIsNone(pattern.search(path.read_text()))
                self.assertNotIn("`seed-genjutsu`, `seed-genjutsu`", path.read_text())
        rules = json.loads((ROOT / ".agents/contracts/rules.json").read_text())["rules"]
        for rule in rules:
            self.assertTrue((ROOT / rule["owner_path"]).is_file(), rule["id"])
            for prefix, mode in (("swap.", "object-swap"), ("restyle.", "restyle")):
                if rule["id"].startswith(prefix):
                    self.assertEqual(
                        rule["owner_path"], f".agents/skills/seed-genjutsu/references/{mode}.md",
                    )
        review = (SKILLS / "prompt-review/references/checklist-seedance-edits.md").read_text()
        for mode in MODES:
            self.assertIn(f"../../seed-genjutsu/references/{mode}.md", review)

    def test_scope_keeps_general_craft_and_production_lifecycle_separate(self):
        text = " ".join((BUNDLE / "SKILL.md").read_text().split())
        for term in (
            "seedance-prompt", "seedance-virtual-portrait", "seedream-character-sheet",
            "template-factory", "never submits, polls or deletes tasks",
            "generation-access.md", "production-policy.md",
            "brief", "direct", "real people", "without asking about account access",
        ):
            with self.subTest(term=term):
                self.assertIn(term, text)
        for name in (
            "seedance-vfx-pipeline", "seedance-vfx-prompt", "source-subject-map",
        ):
            self.assertFalse((SKILLS / name).exists())
            self.assertNotIn(name, text)
        for name in (
            "seedance-prompt", "seedream-character-sheet", "seedance-virtual-portrait",
            "template-factory",
        ):
            alias = ROOT / ".claude/skills" / name
            self.assertTrue((SKILLS / name / "SKILL.md").is_file())
            self.assertTrue(alias.is_symlink())
            self.assertEqual(alias.resolve(), SKILLS / name)
        for path in BUNDLE.rglob("*.md"):
            self.assertNotRegex(path.read_text(), r"(?:load|invoke|call|compose with) `seed-genjutsu`")

    def test_mode_recipes_preserve_direct_inputs_and_caller_owned_changes(self):
        recast = (BUNDLE / "references/motion-recast.md").read_text()
        mapping = (BUNDLE / "references/multi-subject-mapping.md").read_text()
        restyle = (BUNDLE / "references/restyle-grammar.md").read_text()
        self.assertIn("supplied direct references", recast)
        self.assertNotIn("References come only from approved elements", recast)
        self.assertNotIn("location, switch to", recast)
        self.assertIn("caller authorization", recast)
        self.assertNotIn("| Hard limit |", mapping)
        self.assertIn("Historical", mapping)
        self.assertIn("exact model, operation and transport", mapping)
        self.assertNotIn("[Location Change]", restyle)
        self.assertIn("[Motion recast mode](motion-recast.md)", restyle)
        self.assertIn("The caller owns any new reference generation", restyle)

    def test_recast_repairs_and_presets_do_not_authorize_extra_work(self):
        mapping = (BUNDLE / "references/multi-subject-mapping.md").read_text()
        guards = (BUNDLE / "references/guards-and-failures.md").read_text()
        styles = (BUNDLE / "references/style-presets.md").read_text()
        for text in (mapping, guards):
            self.assertIn("specific user approval", text)
        self.assertNotIn("or trim the clip", mapping)
        self.assertNotIn("trim the source so", guards)
        self.assertNotIn("trim to fewer contact events", guards)
        self.assertNotIn("build or select elements", styles)
        self.assertNotIn("If a 480p probe also", styles)
        self.assertIn("supplied direct references", styles)
        self.assertIn("caller", styles)
        self.assertIn("explicitly requested or approved", styles)

    def test_catalog_sync_rejects_retired_bundles_and_dangling_aliases(self):
        for name in RETIRED:
            for location in ("bundle", ".agents/skills", ".claude/skills", "metadata"):
                with self.subTest(name=name, location=location):
                    self.check_retired_registration(name, location)

    def check_retired_registration(self, name, location):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            for directory in (".agents/catalog", ".agents/skills", ".claude/skills", ".agents/contracts"):
                (root / directory).mkdir(parents=True, exist_ok=True)
            registry = {}
            if location == "bundle":
                path = root / ".agents/skills" / name
                path.mkdir()
                (path / "SKILL.md").write_text(f"---\nname: {name}\ndescription: Fixture.\n---\n")
                registry[name] = {"sourceType": "local", "readme_summary": "Fixture."}
            elif location == "metadata":
                registry[name] = {"sourceType": "local", "readme_summary": "Fixture."}
            else:
                (root / location / name).symlink_to("missing-bundle")
            for relative in ("skills-lock.json", ".agents/catalog/skills.json"):
                (root / relative).write_text(json.dumps({"skills": registry}))
            (root / "README.md").write_text(f"| **{name}** | Fixture. |\n")
            (root / "AGENTS.md").write_text("")
            (root / ".agents/catalog/integrity.json").write_text(json.dumps({
                "files": validate_workspace.bundle_hashes(root),
            }))
            (root / ".agents/contracts/rules.json").write_text('{"rules": []}')
            with self.assertRaisesRegex(ValueError, "retired"):
                sync_catalog.desired_outputs(root, refresh_integrity=True)
            portable = {str(path.relative_to(root)) for path in root.rglob("*") if path.is_file()}
            _, findings = validate_workspace.validate_workspace(root, portable)
            self.assertIn(name, {
                finding.path for finding in findings if finding.rule_id == "catalog.retired_skill"
            })


if __name__ == "__main__":
    unittest.main()
