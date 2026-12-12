from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".agents/scripts"))

import editorial
import studio_native_render as native
import studio_project as studio
from production_context import resolve_context
from validate_request import schema_findings


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg required")
class NativeRenderTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.project = Path(temporary.name) / "demo"
        directory = self.project / "scenes/scene-01/s01_sh010"
        directory.mkdir(parents=True)
        (self.project / "project.md").write_text("---\napproval_mode: approve_for_me\n---\n")
        self.source = directory / "s01_sh010_t01_v01.mp4"

    def sync(self, *, audio_duration=9.95, picture_duration=10.041666667, size="96x54"):
        self.make_source(audio_duration, picture_duration, size)
        source_hash = studio.sha256_file(self.source)
        duration = studio.number(max(picture_duration, audio_duration or 0))
        (self.source.parent / "shot.md").write_text(
            f"---\nshot_id: s01_sh010\nstatus: approved\nduration_s: {duration}\n"
            'aspect: "16:9"\nresolution: 720p\n'
            "selected_variant: s01_sh010_t01_v01.mp4\n"
            "takes:\n- filename: s01_sh010_t01_v01.mp4\n"
            f"  sha256: {source_hash}\n  duration_s: {duration}\n---\n"
        )
        studio.sync(self.project)
        self.context = resolve_context(self.project)
        self.root = self.context.studio_root
        self.index = self.root / "index.html"
        self.frame = self.root / "compositions/s01_sh010.html"
        self.output = self.root / "renders/test.mp4"
        # Real media and render integration; selection authorization is isolated here.
        selection = patch.object(editorial, "_selection", return_value={
            "take": {
                "path": self.source.relative_to(self.project).as_posix(),
                "sha256": source_hash,
            },
        })
        selection.start()
        self.addCleanup(selection.stop)
        status = patch.object(studio, "status", return_value={"issues": [], "ok": True})
        status.start()
        self.addCleanup(status.stop)

    def make_source(self, audio_duration, picture_duration, size):
        arguments = [
            "ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i",
            f"testsrc2=size={size}:rate=24:duration={picture_duration}",
        ]
        if audio_duration is not None:
            arguments += [
                "-f", "lavfi", "-i",
                f"sine=frequency=440:sample_rate=32000:duration={audio_duration}",
                "-c:a", "aac",
            ]
        subprocess.run(
            [*arguments, "-c:v", "libx264", "-pix_fmt", "yuv420p",
             "-colorspace", "bt709", "-color_primaries", "bt709",
             "-color_trc", "bt709", "-color_range", "tv",
             "-x264-params", "colorprim=bt709:transfer=bt709:colormatrix=bt709:range=tv",
             str(self.source)],
            check=True, capture_output=True,
        )

    def render(self, runner=subprocess.run):
        return studio.render(
            self.context, "test", "delivery", runner, preserve_native=True,
        )

    def edit(self, path, old, new):
        path.write_text(path.read_text().replace(old, new))

    def test_real_render_preserves_241_frames_and_short_native_audio(self):
        self.sync()
        record_path = self.render()
        record = json.loads(record_path.read_text())
        self.assertEqual(schema_findings(record, "studio-render-record.schema.json"), [])
        receipt = record["renderer"]
        self.assertEqual(receipt["picture_frames"], 241)
        self.assertTrue(all(receipt["checks"].values()))
        self.assertEqual(receipt["backend"], "ffmpeg-native-full-take-v1")
        self.assertEqual(receipt["arguments"][-1], "studio/renders/test.mp4")
        self.assertIn("--preserve-native", record["hyperframes"]["arguments"])
        self.assertEqual(record["produced_by"], "render")
        before = native._timing(self.source, subprocess.run)
        after = native._timing(self.output, subprocess.run)
        self.assertEqual(before["timestamps"], after["timestamps"])
        self.assertEqual(before["packets"], after["packets"])
        self.assertTrue(receipt["checks"]["color_metadata"])
        self.assertEqual(after["audio"][0]["sample_rate"], "32000")
        self.assertLess(float(after["audio"][0]["duration"]), float(after["video"]["duration"]))

    def test_long_audio_tail_is_not_cut_to_picture(self):
        self.sync(picture_duration=25 / 24, audio_duration=1.5)
        self.assertEqual(self.index.read_text().count('data-duration="1.5"'), 2)
        self.assertIn('data-duration="1.5"', self.frame.read_text())
        self.render()
        after = native._timing(self.output, subprocess.run)
        self.assertEqual(len(after["timestamps"]), 25)
        self.assertGreater(float(after["audio"][0]["duration"]), float(after["video"]["duration"]))
        self.assertEqual(after["packets"], native._timing(self.source, subprocess.run)["packets"])

    def test_long_audio_tail_requires_consistent_whole_take_declarations(self):
        self.sync(picture_duration=25 / 24, audio_duration=1.5)
        self.edit(self.frame, 'data-duration="1.5"', 'data-duration="1.042"')
        with self.assertRaisesRegex(studio.StudioError, "retiming"):
            self.render()
        self.edit(self.index, 'data-duration="1.5"', 'data-duration="1.042"')
        self.render()
        self.assertEqual(native._timing(self.output, subprocess.run)["packets"],
                         native._timing(self.source, subprocess.run)["packets"])

    def test_container_duration_needs_packets_covering_the_audio_tail(self):
        self.sync(picture_duration=25 / 24, audio_duration=1.5)

        def missing_tail(arguments, **kwargs):
            result = subprocess.run(arguments, check=kwargs.pop("check", False), **kwargs)
            if "-show_packets" in arguments:
                data = json.loads(result.stdout)
                data["packets"] = data["packets"][:-6]
                result.stdout = json.dumps(data)
            return result

        with self.assertRaisesRegex(studio.StudioError, "retiming"):
            self.render(missing_tail)
        self.assertFalse(self.output.exists())

    def test_canvas_uses_square_pixels_after_scaling_and_padding(self):
        self.sync(size="96x58", picture_duration=25 / 24, audio_duration=0.9)
        self.render()
        video = native._timing(self.output, subprocess.run)["video"]
        self.assertEqual((video["width"], video["height"]), (1280, 720))
        self.assertEqual(video["sample_aspect_ratio"], "1:1")
        self.assertEqual(video["display_aspect_ratio"], "16:9")

    def test_silent_source_stays_silent(self):
        self.sync(audio_duration=None)
        self.render()
        self.assertEqual(native._timing(self.output, subprocess.run)["audio"], [])

    def test_unsupported_edits_are_rejected_without_output(self):
        self.sync()
        edits = [
            (self.index, 'data-start="0"', 'data-start="1"'),
            (self.index, 'data-start="0"', 'data-start="1/0"'),
            (self.index, 'data-duration="10.042"', 'data-duration="10"'),
            (self.index, 'data-fps="24"', 'data-fps="30"'),
            (self.frame, 'data-start="0"', 'data-start="1"'),
            (self.frame, "playsinline", 'muted playsinline'),
            (self.frame, "playsinline", 'data-playback-rate="2" playsinline'),
            (self.frame, "object-fit: contain", "object-fit: cover"),
            (self.frame, "object-fit: contain", "object-fit: con tain"),
            (self.index, 'window.__timelines["main"]', 'window.__timelines["ma in"]'),
            (self.index, studio.FRAMES_MARKER, "<div>extra overlay</div>"),
            (self.index, "tl.seek(0);", "tl.seek(1);"),
            (self.index, 'data-width="1280"', 'data-width="1279"'),
        ]
        for path, old, new in edits:
            original = path.read_text()
            with self.subTest(old=old, new=new):
                self.assertIn(old, original)
                self.edit(path, old, new)
                try:
                    with self.assertRaises(studio.StudioError):
                        self.render()
                    self.assertFalse(self.output.exists())
                    self.assertFalse(self.output.with_suffix(".mp4.render.json").exists())
                finally:
                    path.write_text(original)

    def test_selection_failure_never_runs_encoder(self):
        self.sync()
        with (
            patch.object(editorial, "_selection", side_effect=editorial.EditorialError("stale")),
            self.assertRaisesRegex(studio.StudioError, "stale"),
        ):
            self.render()
        self.assertFalse(self.output.exists())

    def test_cli_rejects_missing_selection_evidence_without_traceback(self):
        self.sync()
        result = subprocess.run(
            [sys.executable, studio.__file__, "render", str(self.project),
             "--name", "test", "--preserve-native"],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 1)
        self.assertNotIn("Traceback", result.stderr)
        report = json.loads(result.stdout)
        self.assertFalse(report["ok"])
        self.assertIn("selection", report["error"].lower())
        self.assertFalse(self.output.exists())

    def test_unit_render_routes_to_native_export_and_records_scope(self):
        self.sync()
        unit = self.project / "units/ep001"
        unit.mkdir(parents=True)
        self.root.rename(unit / "studio")
        (unit / "unit.md").write_text("# Episode one\n")
        (self.project / "scenes/scene-01/scene.md").write_text("# The opening\n")
        (self.project / "production.json").write_text(json.dumps({
            "schema_version": 1, "format": "episodic-show", "deliverables": [],
            "units": [{"id": "ep001", "kind": "episode", "brief": "units/ep001/unit.md",
                       "scene_ids": ["scene-01"]}],
        }))
        args = studio.build_parser().parse_args([
            "render", str(self.project), "--unit", "ep001", "--preserve-native", "--name", "test",
        ])
        result, code = studio.run(args)
        self.assertEqual(code, 0)
        record = json.loads(Path(result["record"]).read_text())
        self.assertEqual(record["context"], resolve_context(self.project, "ep001").identity())
        self.assertEqual(record["output"]["path"], "units/ep001/studio/renders/test.mp4")
        self.assertEqual(record["renderer"]["backend"], "ffmpeg-native-full-take-v1")
        self.assertFalse(self.root.exists())

    def test_changed_decision_after_encode_prevents_publication(self):
        self.sync()
        selection = {"take": {"sha256": studio.sha256_file(self.source)}}
        with (
            patch.object(editorial, "_selection", side_effect=[
                selection, editorial.EditorialError("selection expired"),
            ]),
            self.assertRaisesRegex(studio.StudioError, "selection expired"),
        ):
            self.render()
        self.assertFalse(self.output.exists())
        self.assertFalse(self.output.with_suffix(".mp4.render.json").exists())

    def test_missing_audio_packet_hash_cannot_prove_preservation(self):
        self.sync()

        def incomplete_probe(arguments, **kwargs):
            result = subprocess.run(arguments, check=kwargs.pop("check", False), **kwargs)
            if "-show_packets" in arguments:
                data = json.loads(result.stdout)
                data["packets"][0].pop("data_hash")
                result.stdout = json.dumps(data)
            return result

        with self.assertRaisesRegex(studio.StudioError, "packet"):
            self.render(incomplete_probe)
        self.assertFalse(self.output.exists())

    def test_previous_record_is_protected_even_if_the_output_is_missing(self):
        self.sync()
        record = self.output.with_suffix(".mp4.render.json")
        record.write_bytes(b"prior record")
        with self.assertRaisesRegex(studio.StudioError, "already exists"):
            self.render()
        self.assertEqual(record.read_bytes(), b"prior record")
        self.assertFalse(self.output.exists())

    def test_encoder_failure_removes_partial_output(self):
        self.sync()

        def fail(arguments, **kwargs):
            if arguments[0] == "ffmpeg" and "-copyts" in arguments:
                Path(arguments[-1]).write_bytes(b"partial")
                return subprocess.CompletedProcess(arguments, 1, "", "encode failed")
            return subprocess.run(arguments, check=kwargs.pop("check", False), **kwargs)

        with self.assertRaisesRegex(studio.StudioError, "encode failed"):
            self.render(fail)
        self.assertEqual(list(self.output.parent.iterdir()), [])

    def test_encoder_failure_preserves_concurrent_output(self):
        self.sync()

        def fail(arguments, **kwargs):
            if arguments[0] == "ffmpeg" and "-copyts" in arguments:
                self.output.write_bytes(b"other render")
                return subprocess.CompletedProcess(arguments, 1, "", "encode failed")
            return subprocess.run(arguments, check=kwargs.pop("check", False), **kwargs)

        with self.assertRaisesRegex(studio.StudioError, "encode failed"):
            self.render(fail)
        self.assertEqual(self.output.read_bytes(), b"other render")

    def test_publication_refuses_concurrent_output_or_record(self):
        self.sync(picture_duration=25 / 24, audio_duration=0.9)
        record = self.output.with_suffix(".mp4.render.json")
        probe = studio.probe_media
        for destination in (self.output, record):
            with self.subTest(destination=destination.name):
                def collide(path, runner, destination=destination):
                    result = probe(path, runner)
                    destination.write_bytes(b"other writer")
                    return result

                with (
                    patch.object(studio, "probe_media", side_effect=collide),
                    self.assertRaisesRegex(studio.StudioError, "already exists"),
                ):
                    self.render()
                self.assertEqual(destination.read_bytes(), b"other writer")
                self.assertEqual(list(self.output.parent.iterdir()), [destination])
                destination.unlink()

    def test_changed_tree_discards_verified_render(self):
        self.sync()

        def change(arguments, **kwargs):
            result = subprocess.run(arguments, check=kwargs.pop("check", False), **kwargs)
            if arguments[0] == "ffmpeg" and "-xerror" in arguments:
                self.index.write_text(self.index.read_text() + "\n<!-- concurrent edit -->")
            return result

        with self.assertRaisesRegex(studio.StudioError, "changed during"):
            self.render(change)
        self.assertFalse(self.output.exists())

    def test_earlier_render_cannot_be_overwritten(self):
        self.sync()
        self.render()
        original = studio.sha256_file(self.output)
        with self.assertRaisesRegex(studio.StudioError, "already exists"):
            self.render()
        self.assertEqual(studio.sha256_file(self.output), original)

    def test_hdr_and_missing_color_metadata_require_a_scoped_conversion(self):
        self.sync()
        original = native._timing
        for transfer in ("smpte2084", None):
            def hdr(path, runner, transfer=transfer):
                result = original(path, runner)
                result["video"]["color_transfer"] = transfer
                return result

            with (
                self.subTest(transfer=transfer),
                patch.object(native, "_timing", side_effect=hdr),
                self.assertRaisesRegex(studio.StudioError, "BT.709"),
            ):
                self.render()
            self.assertFalse(self.output.exists())


class NativeParserTests(unittest.TestCase):
    def test_opt_in_flag_is_explicit(self):
        parser = studio.build_parser()
        self.assertFalse(parser.parse_args(["render", "project"]).preserve_native)
        self.assertTrue(parser.parse_args(["render", "project", "--preserve-native"]).preserve_native)

    def test_partial_option_cannot_select_native_export(self):
        with tempfile.TemporaryDirectory() as project:
            result = subprocess.run(
                [sys.executable, studio.__file__, "render", project, "--pres"],
                capture_output=True, text=True, check=False,
            )
        self.assertEqual(result.returncode, 2)
        self.assertIn("--pres", result.stderr)


if __name__ == "__main__":
    unittest.main()
