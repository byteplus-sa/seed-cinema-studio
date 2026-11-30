import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / ".agents/skills"


class StreamProfiles(unittest.TestCase):
    def test_conform_uses_measured_stream_not_model_name(self):
        for path in (
            "color-grade-palettes/SKILL.md", "film-production/references/production-defaults.md",
        ):
            with self.subTest(path=path):
                text = (ROOT / path).read_text()
                for field in ("pix_fmt", "color_range", "color_primaries", "color_transfer", "color_space"):
                    self.assertIn(field, text)
                for scenario in ("unknown", "conflicting", "8-bit", "10-bit", "HDR"):
                    self.assertIn(scenario, text)
                self.assertIn("ffprobe", text)
                self.assertNotIn("Decode 10-bit HEVC finals as limited-range BT.709", text)

    def test_shared_conform_guide_distinguishes_measured_stream_scenarios(self):
        text = (ROOT / "color-grade-palettes/SKILL.md").read_text()
        scenarios = {
            "Matching 8-bit SDR": ("no bit-depth reduction", "retain correct tags"),
            "10-bit limited BT.709": ("8-bit", "reduce", "dither once"),
            "10-bit target matching": ("keep high bit depth", "omit"),
            "Full-range, different primaries/matrix or HDR": (
                "approved", "conversion", "tone mapping", "tagging alone",
            ),
            "Missing, unknown or conflicting": ("stop", "authoritative", "inspection", "do not assume"),
        }
        for scenario, clauses in scenarios.items():
            with self.subTest(scenario=scenario):
                rows = [line.lower() for line in text.splitlines() if line.startswith("| " + scenario)]
                self.assertEqual(len(rows), 1)
                for clause in clauses:
                    self.assertIn(clause, rows[0])
        self.assertIn("untouched master", text)
        self.assertIn("lossless intermediates", text)
        self.assertIn("never a model", text)


if __name__ == "__main__":
    unittest.main()
