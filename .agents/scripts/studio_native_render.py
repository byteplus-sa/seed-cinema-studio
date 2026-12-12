"""Fail-closed full-take Studio export with packet-identical native audio."""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
from fractions import Fraction
from pathlib import Path
from typing import Any

import editorial
import studio_project as studio
from production_context import ProductionContext


def _run(arguments: list[str], runner: studio.Runner) -> subprocess.CompletedProcess[str]:
    try:
        result = runner(
            arguments, capture_output=True, text=True, check=False,
            env=studio.hyperframes_environment(), timeout=studio.RENDER_TIMEOUT_S,
        )
    except subprocess.TimeoutExpired:
        raise studio.StudioError(f"{arguments[0]} timed out") from None
    if result.returncode:
        raise studio.StudioError(f"{arguments[0]} failed: {result.stderr[-400:]}")
    return result


def _probe(path: Path, runner: studio.Runner, *options: str) -> dict[str, Any]:
    result = _run(["ffprobe", "-v", "error", *options, "-of", "json", str(path)], runner)
    try:
        document = json.loads(result.stdout)
        if not isinstance(document, dict):
            raise TypeError("Expected an object")
        return document
    except (ValueError, TypeError):
        raise studio.StudioError("Malformed native-preservation probe") from None


def _shape(node: editorial.Node) -> Any:
    attributes = {
        key: ("1" if key == "data-duration" else str(Fraction(value))
              if key in {"data-start", "data-fps", "data-width", "data-height", "data-track-index"}
              else value)
        for key, value in node.attributes.items()
        if key not in {"data-hf-id", "data-label"}
    }
    return (
        node.tag, attributes, node.text.strip(),
        [_shape(child) for child in node.children],
    )


def _dimensions(attributes: dict[str, str]) -> tuple[int, int]:
    values = tuple(editorial._positive(attributes, key) for key in ("data-width", "data-height"))
    if any(value != int(value) or int(value) % 2 for value in values):
        raise studio.StudioError("Native export needs positive even canvas dimensions")
    return int(values[0]), int(values[1])


def _timing(path: Path, runner: studio.Runner) -> dict[str, Any]:
    document = _probe(path, runner, "-show_streams", "-show_format")
    streams = document["streams"]
    videos = [stream for stream in streams if stream["codec_type"] == "video"]
    audio = [stream for stream in streams if stream["codec_type"] == "audio"]
    if len(videos) != 1 or len(audio) > 1 or len(streams) != len(videos) + len(audio):
        raise studio.StudioError("Native export supports one video and at most one audio stream")
    video = videos[0]
    base = Fraction(video["time_base"])
    timestamps = [
        str(Fraction(frame["best_effort_timestamp"]) * base)
        for frame in _probe(
            path, runner, "-select_streams", "v:0", "-show_frames",
            "-show_entries", "frame=best_effort_timestamp",
        )["frames"]
    ]
    if not timestamps or timestamps[0] != "0":
        raise studio.StudioError("Native export requires picture beginning at zero")
    packets = _probe(
        path, runner, "-select_streams", "a:0", "-show_packets",
        "-show_data_hash", "sha256",
        "-show_entries", "packet=pts,dts,duration,data_hash,side_data_list",
    ).get("packets", [])
    if audio:
        if audio[0]["codec_name"] != "aac" or not packets:
            raise studio.StudioError("Native MP4 export requires a populated AAC track")
        if any(not re.fullmatch(r"SHA256:[0-9a-f]{64}", packet.get("data_hash", ""))
               for packet in packets):
            raise studio.StudioError("Native export needs a SHA-256 payload hash for every AAC packet")
        audio_base = Fraction(audio[0]["time_base"])
        packets = [
            {
                **packet,
                **{key: str(Fraction(packet[key]) * audio_base)
                   for key in ("pts", "dts", "duration")},
            }
            for packet in packets
        ]
    return {
        "video": video, "audio": audio, "timestamps": timestamps, "packets": packets,
        "duration": str(Fraction(video["duration_ts"]) * base),
        "container_duration": document["format"]["duration"],
    }


def _plan(context: ProductionContext, runner: studio.Runner) -> dict[str, Any]:
    shots = studio.discover_shots(context)
    if len(shots) != 1:
        raise studio.StudioError("Native export currently supports exactly one full-take shot")
    shot = shots[0]
    selection = editorial._selection(context, shot)
    text = studio.read_text(context.studio_root / "index.html")
    parsed = editorial.EditParser(text)
    roots = [node for node in parsed.nodes if node.attributes.get("data-composition-id") == "main"]
    if len(roots) != 1:
        raise studio.StudioError("Native export needs one main composition")
    root = roots[0]
    width, height = _dimensions(root.attributes)
    fps = editorial._positive(root.attributes, "data-fps")
    if len(root.children) != 1:
        raise studio.StudioError("Native export rejects extra tracks or overlays")
    host = root.children[0]
    expected = studio.root_html(width, height, fps).replace(
        studio.FRAMES_MARKER,
        studio.host_html(shot.shot_id, 0, 1, width, height) + studio.FRAMES_MARKER,
    )
    if _shape(parsed.document) != _shape(editorial.EditParser(expected).document):
        raise studio.StudioError("Unsupported Studio edit for native export")
    frame_path = editorial._studio_file(
        context, host.attributes["data-composition-src"], "compositions/",
    )
    frame = editorial.EditParser(studio.read_text(frame_path))
    videos = [node for node in frame.nodes if node.tag == "video"]
    if len(videos) != 1:
        raise studio.StudioError("Native export needs exactly one video clip")
    video = videos[0]
    source = editorial._studio_file(context, video.attributes["src"], "assets/")
    source_sha256 = studio.sha256_file(source)
    if source_sha256 != selection["take"]["sha256"]:
        raise studio.StudioError("Placed native source differs from the selected take")
    timing = _timing(source, runner)
    media = timing["video"]
    if any(media.get(key) != value for key, value in {
        "color_space": "bt709", "color_primaries": "bt709",
        "color_transfer": "bt709", "color_range": "tv",
    }.items()):
        raise studio.StudioError("Native export requires verified limited-range BT.709 SDR")
    if (
        Fraction(media["r_frame_rate"]) != Fraction(str(fps))
        or Fraction(media["avg_frame_rate"]) != Fraction(str(fps))
        or Fraction(media.get("sample_aspect_ratio", "1:1").replace(":", "/")) != 1
        or Fraction(str(studio.display_rotation(media))) != 0
    ):
        raise studio.StudioError("Native export rejects rate, aspect or rotation adaptations")
    expected_frame = studio.frame_html(
        shot.shot_id, source.name, 1, 0, width, height, bool(timing["audio"]),
    )
    if _shape(frame.document) != _shape(editorial.EditParser(expected_frame).document):
        raise studio.StudioError("Native export rejects clip edits or audio processing")
    # Sync uses the container duration. Only a real AAC tail can extend the picture.
    picture = Fraction(timing["duration"])
    durations = [picture]
    if timing["packets"]:
        container = Fraction(timing["container_duration"])
        audio_end = max(
            Fraction(packet["pts"]) + Fraction(packet["duration"])
            for packet in timing["packets"]
        )
        if audio_end > picture and abs(container - audio_end) <= Fraction(1, 1000):
            durations.append(container)
    declared = [Fraction(node.attributes["data-duration"]) for node in (root, host, video)]
    # All three declarations must describe the same take, rounded to milliseconds.
    if len(set(declared)) != 1 or not any(
        abs(declared[0] - duration) <= Fraction(1, 2000) for duration in durations
    ):
        raise studio.StudioError("Native export rejects trims, padding or retiming")
    if json.loads(studio.read_text(context.studio_root / "hyperframes.json")) != {
        "$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
        "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"},
        "media": {"autoProxy": True},
    }:
        raise studio.StudioError("Native export rejects unsupported Studio configuration")
    return {
        "source": source, "sha256": source_sha256, "timing": timing,
        "selection": selection,
        "width": width, "height": height,
    }


def export(
    context: ProductionContext, output: Path, quality: str, runner: studio.Runner,
) -> dict[str, Any]:
    try:
        plan = _plan(context, runner)
        source = plan["source"]
        timing = plan["timing"]
        width, height = plan["width"], plan["height"]
        crf = {"draft": "28", "looks": "16", "standard": "20", "delivery": "18", "high": "18"}[quality]
        base = Fraction(timing["video"]["time_base"])
        if base.numerator != 1:
            raise studio.StudioError("Native export needs an integral MP4 picture timescale")
        arguments = [
            "ffmpeg", "-v", "error", "-n", "-copyts", "-i", str(source),
            "-map", "0:v:0", "-map", "0:a:0?",
            "-vf", (f"scale={width}:{height}:force_original_aspect_ratio=decrease:"
                    f"force_divisible_by=2:flags=lanczos,pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,setsar=1"),
            "-c:v", "libx264", "-crf", crf, "-preset", "medium", "-pix_fmt", "yuv420p",
            "-colorspace", "bt709", "-color_primaries", "bt709",
            "-color_trc", "bt709", "-color_range", "tv",
            "-x264-params", "colorprim=bt709:transfer=bt709:colormatrix=bt709:range=tv",
            "-fps_mode", "passthrough", "-video_track_timescale", str(base.denominator),
            "-c:a", "copy", "-movflags", "+faststart", str(output),
        ]
        version = _run(["ffmpeg", "-version"], runner).stdout.splitlines()[0]
        _run(arguments, runner)
        actual = _timing(output, runner)
        audio_keys = ("codec_name", "sample_rate", "channels", "channel_layout", "duration_ts", "time_base")
        checks = {
            "picture_timestamps": timing["timestamps"] == actual["timestamps"],
            "picture_duration": timing["duration"] == actual["duration"],
            "audio_packets": timing["packets"] == actual["packets"],
            "audio_stream": [
                {key: item.get(key) for key in audio_keys} for item in timing["audio"]
            ] == [
                {key: item.get(key) for key in audio_keys} for item in actual["audio"]
            ],
            "dimensions": (
                (actual["video"]["width"], actual["video"]["height"]) == (width, height)
                and Fraction(actual["video"]["sample_aspect_ratio"].replace(":", "/")) == 1
                and Fraction(actual["video"]["display_aspect_ratio"].replace(":", "/")) == Fraction(width, height)
            ),
            "color_metadata": all(
                actual["video"].get(key) == timing["video"].get(key)
                for key in ("color_space", "color_primaries", "color_transfer", "color_range")
            ),
            "source_unchanged": studio.sha256_file(source) == plan["sha256"],
        }
        if not all(checks.values()):
            raise studio.StudioError(f"Native preservation verification failed: {checks}")
        _run(["ffmpeg", "-v", "error", "-xerror", "-i", str(output), "-f", "null", "-"], runner)
        # Decisions and take manifests live outside the Studio input tree.
        shots = studio.discover_shots(context)
        if len(shots) != 1 or editorial._selection(context, shots[0]) != plan["selection"]:
            raise studio.StudioError("Take selection changed during the native render")
        return {
            "backend": "ffmpeg-native-full-take-v1", "version": version,
            "implementation_sha256": studio.sha256_file(Path(__file__)),
            "arguments": [
                str(Path(argument).relative_to(context.production_root))
                if argument in {str(source), str(output)} else argument
                for argument in arguments
            ],
            "source": {
                "path": source.relative_to(context.production_root).as_posix(),
                "sha256": plan["sha256"],
            },
            "checks": checks, "picture_frames": len(actual["timestamps"]),
            "audio_packets": len(actual["packets"]),
            "timeline_sha256": hashlib.sha256(json.dumps(actual["timestamps"]).encode()).hexdigest(),
        }
    except studio.StudioError:
        raise
    except (KeyError, ValueError, TypeError, IndexError, ZeroDivisionError) as error:
        raise studio.StudioError(f"Unsupported native export: {error}") from error
