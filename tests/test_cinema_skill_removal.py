import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".agents/skills"
REMOVED = {
    "roblox-style-voice", "media-review", "narrated-animated-short", "story-short-voice",
}
RETAINED = {"illustrated-story-short", "seed-tts-3"}
sys.path.insert(0, str(ROOT / ".agents/scripts"))

import sync_catalog
import validate_workspace


class CinemaSkillRemovalTests(unittest.TestCase):
    def test_removed_bundles_and_aliases_are_absent_including_dangling_links(self):
        for name in REMOVED:
            for directory in (".agents", ".claude", ".trae", ".codex", ".opencode"):
                path = ROOT / directory / "skills" / name
                with self.subTest(path=path):
                    self.assertFalse(path.exists())
                    self.assertFalse(path.is_symlink())

    def test_catalog_lock_integrity_and_readme_do_not_advertise_removed_skills(self):
        for relative in ("skills-lock.json", ".agents/catalog/skills.json"):
            registry = json.loads((ROOT / relative).read_text())["skills"]
            with self.subTest(path=relative):
                self.assertFalse(REMOVED & registry.keys())
                self.assertTrue(RETAINED <= registry.keys())
                for entry in registry.values():
                    self.assertFalse(REMOVED & set(entry.get("dependencies", [])))
        inventory = json.loads((ROOT / ".agents/catalog/integrity.json").read_text())["files"]
        readme = (ROOT / "README.md").read_text()
        for name in REMOVED:
            with self.subTest(name=name):
                self.assertFalse(any(
                    path.startswith(f".agents/skills/{name}/") for path in inventory
                ))
                self.assertNotIn(f"| **{name}** |", readme)

    def test_retained_skills_keep_complete_bundles_relative_aliases_and_boundaries(self):
        for name in RETAINED:
            with self.subTest(name=name):
                bundle = SKILLS / name
                metadata, findings = validate_workspace.validate_skill(bundle / "SKILL.md")
                self.assertEqual(findings, [])
                self.assertEqual(metadata["name"], name)
                self.assertTrue(any((bundle / "references").glob("*.md")))
                alias = ROOT / ".claude/skills" / name
                self.assertTrue(alias.is_symlink())
                self.assertEqual(alias.readlink().as_posix(), f"../../.agents/skills/{name}")
                self.assertEqual(alias.resolve(), bundle)
                self.assertEqual((ROOT / "README.md").read_text().count(f"| **{name}** |"), 1)
        illustrated = (SKILLS / "illustrated-story-short/SKILL.md").read_text()
        self.assertIn("`seed-tts-3` for **speech prompting**", illustrated)
        self.assertIn("`film-production` **once**", illustrated)
        speech = (SKILLS / "seed-tts-3/SKILL.md").read_text()
        self.assertIn("Do not make API calls", speech)
        self.assertIn("Do not load or require another skill", speech)

    def test_active_documents_agent_prompts_and_evals_have_no_removed_routes(self):
        documents = [ROOT / "AGENTS.md", ROOT / "README.md"]
        documents += list((ROOT / ".agents/contracts").rglob("*.md"))
        documents += [
            path for path in SKILLS.rglob("*")
            if path.suffix in {".md", ".json", ".yaml"} and path.is_file()
        ]
        pattern = re.compile(
            r"(?<![\w-])(?:" + "|".join(sorted(REMOVED)) + r")(?![\w-])"
        )
        for path in documents:
            with self.subTest(path=path.relative_to(ROOT)):
                self.assertNotRegex(path.read_text(), pattern)

    def test_general_animation_routes_to_film_and_illustrated_route_is_retained(self):
        for relative in (
            "README.md", ".agents/contracts/routing.md", ".agents/skills/hyperframes/SKILL.md",
        ):
            lines = (ROOT / relative).read_text().splitlines()
            for intent, route in (
                ("Original animated short led by narration across visual styles", "film-production"),
                ("Original narrated illustrated story short or Zelva-inspired short",
                 "illustrated-story-short"),
            ):
                with self.subTest(path=relative, intent=intent):
                    row = next((line for line in lines if f"| {intent} |" in line), "")
                    self.assertTrue(row.startswith(f"| {intent} | `{route}`"), row)

    def test_os_player_fallback_keeps_stage_gates_and_speech_stays_prompt_only(self):
        policy = " ".join((ROOT / ".agents/contracts/production-policy.md").read_text().split())
        self.assertIn("OS-native player", policy)
        self.assertIn("never replaces the stage checkpoint", policy)
        routing = (ROOT / ".agents/contracts/routing.md").read_text()
        row = next((
            line for line in routing.splitlines()
            if "| Standalone Seed TTS 3 narration or tags-only performance revision |" in line
        ), "")
        self.assertIn("`seed-tts-3`", row)
        self.assertIn("prompt-only", row)
        self.assertIn("generation-access.md", row)
        self.assertNotIn("`film-production`", row)

    def test_validator_and_catalog_sync_reject_reintroduced_skills(self):
        for name in REMOVED:
            for location in ("bundle", "catalog", "lock", ".agents/skills", ".claude/skills"):
                with self.subTest(name=name, location=location):
                    self.check_reintroduced_skill(name, location)

    def check_reintroduced_skill(self, name, location):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            for directory in (
                ".agents/catalog", ".agents/skills", ".agents/contracts", ".claude/skills",
            ):
                (root / directory).mkdir(parents=True)
            catalog = {}
            lock = {}
            entry = {"sourceType": "local", "readme_summary": "Fixture."}
            if location == "bundle":
                bundle = root / ".agents/skills" / name
                bundle.mkdir()
                (bundle / "SKILL.md").write_text(
                    f"---\nname: {name}\ndescription: Fixture.\n---\n"
                )
                catalog[name] = entry
                lock[name] = entry
            elif location == "catalog":
                catalog[name] = entry
            elif location == "lock":
                lock[name] = entry
            else:
                (root / location / name).symlink_to("missing-bundle")
            (root / ".agents/catalog/skills.json").write_text(json.dumps({"skills": catalog}))
            (root / "skills-lock.json").write_text(json.dumps({"skills": lock}))
            (root / ".agents/catalog/integrity.json").write_text(json.dumps({
                "files": validate_workspace.bundle_hashes(root),
            }))
            (root / ".agents/contracts/rules.json").write_text('{"rules": []}')
            (root / "README.md").write_text("")
            (root / "AGENTS.md").write_text("")
            _, findings = validate_workspace.validate_workspace(root, set())
            self.assertIn(name, {
                finding.path for finding in findings if finding.rule_id == "catalog.retired_skill"
            })
            with self.assertRaisesRegex(ValueError, "retired"):
                sync_catalog.desired_outputs(root, refresh_integrity=True)


if __name__ == "__main__":
    unittest.main()
