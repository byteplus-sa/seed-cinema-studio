import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".agents/skills"
RETAINED = {"hyperframes", "hyperframes-cli", "hyperframes-registry"}
RETIRED = {
    f"hyperframes-{name}"
    for name in ("core", "animation", "keyframes", "creative", "studio", "audio")
}
UPSTREAM_HASHES = {
    "hyperframes": "bb68ab14f214cf53a3c863863b7aca90d662417094a1180a33b6976cdf3c4506",
    "hyperframes-cli": "a1c6605f1eac6e0145082024543ea232de29ef3de9c6219d678236412dffdef7",
    "hyperframes-registry": "dc17b1d44ad2cf992e5ab7e3edb83ce0d7ad847ebc660ec513b0c40e660abf09",
}
sys.path.insert(0, str(ROOT / ".agents/scripts"))

import sync_catalog
import validate_workspace


class HyperframesConsolidationTests(unittest.TestCase):
    def test_exactly_three_entrypoints_and_relative_aliases_remain(self):
        installed = {path.name for path in SKILLS.glob("hyperframes*")}
        self.assertEqual(installed, RETAINED)
        for name in RETAINED:
            alias = ROOT / ".claude/skills" / name
            self.assertTrue(alias.is_symlink())
            self.assertEqual(str(alias.readlink()), f"../../.agents/skills/{name}")
            self.assertEqual(alias.resolve(), SKILLS / name)
            self.assertEqual(
                list((SKILLS / name).rglob("SKILL.md")), [SKILLS / name / "SKILL.md"],
            )
        for name in RETIRED | {"media-use"}:
            for location in (SKILLS / name, ROOT / ".claude/skills" / name):
                with self.subTest(path=location):
                    self.assertFalse(location.exists())
                    self.assertFalse(location.is_symlink())

    def test_catalog_lock_and_readme_record_skills_only_release(self):
        catalog = json.loads((ROOT / ".agents/catalog/skills.json").read_text())["skills"]
        lock = json.loads((ROOT / "skills-lock.json").read_text())["skills"]
        readme = (ROOT / "README.md").read_text()
        for registry in (catalog, lock):
            self.assertEqual({name for name in registry if name.startswith("hyperframes")}, RETAINED)
        for name, digest in UPSTREAM_HASHES.items():
            with self.subTest(name=name):
                self.assertEqual(catalog[name]["source_revision"], "v0.10.15")
                self.assertEqual(catalog[name]["upstream_hash"], digest)
                self.assertEqual(lock[name]["computedHash"], digest)
                self.assertEqual(lock[name]["skillPath"], f"skills/{name}/SKILL.md")
                self.assertIn("0.8.141", catalog[name]["overlay_notes"])
                self.assertEqual(readme.count(f"| **{name}** |"), 1)
        self.assertIn("v0.10.15", readme)
        self.assertIn("0.8.141", readme)

    def test_callers_and_reference_links_resolve_without_retired_routes(self):
        documents = [ROOT / "AGENTS.md", ROOT / "README.md"]
        documents += list((ROOT / ".agents/contracts").glob("*.md"))
        documents += list(SKILLS.rglob("*.md"))
        pattern = re.compile(r"(?<![\w-])hyperframes-(?:core|animation|keyframes|creative|studio|audio)(?![\w-])")
        for document in documents:
            with self.subTest(path=document.relative_to(ROOT)):
                self.assertIsNone(pattern.search(document.read_text()))
        portable = {
            str(path.relative_to(ROOT))
            for path in validate_workspace.installed_files(ROOT)
        } | validate_workspace.read_inventory(ROOT, None)
        self.assertEqual(validate_workspace.validate_links(ROOT, documents, portable), [])

    def test_audio_helpers_and_legacy_runtime_boundary_are_explicit(self):
        bundle = SKILLS / "hyperframes"
        for relative in (
            "references/format.md", "references/motion.md", "references/look.md",
            "references/runtimes.md", "references/mixing.md",
            "references/workspace-overlay.md", "references/vendor-provenance.md",
            "audio/scripts/carve.mjs", "audio/scripts/extract-audio-data.py",
            "audio/scripts/trusted_program.py",
            "assets/frame-presets/code-editorial/fonts/Inter-400.woff2",
            "assets/frame-presets/code-editorial/fonts/OFL-inter.txt",
        ):
            with self.subTest(path=relative):
                self.assertTrue((bundle / relative).is_file())
        wrapper = (ROOT / ".agents/scripts/studio_project.py").read_text()
        self.assertIn('HYPERFRAMES_VERSION = "0.8.141"', wrapper)
        launcher = (bundle / "scripts/plugin-cli.mjs").read_text()
        self.assertIn("0.9.80", launcher)
        overlay = " ".join((bundle / "references/workspace-overlay.md").read_text().split())
        for concept in (
            "0.8.141", "0.9.80", "security floor", "explicit user scope",
            "independent audio tails", "HYPERFRAMES_NO_TELEMETRY=1",
            "locked brand tokens", "non-Latin", "not visual or listening approval",
        ):
            with self.subTest(concept=concept):
                self.assertIn(concept, overlay)

    def test_retired_bundles_metadata_and_dangling_aliases_are_rejected(self):
        for name in RETIRED:
            for location in ("bundle", "metadata", ".agents/skills", ".claude/skills"):
                with self.subTest(name=name, location=location):
                    self.check_retired_registration(name, location)

    def check_retired_registration(self, name, location):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            for directory in (".agents/catalog", ".agents/skills", ".claude/skills",
                              ".agents/contracts"):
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
            _, findings = validate_workspace.validate_workspace(root, set())
            self.assertIn(name, {
                finding.path for finding in findings if finding.rule_id == "catalog.retired_skill"
            })


if __name__ == "__main__":
    unittest.main()
