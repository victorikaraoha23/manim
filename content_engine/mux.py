"""Combine video, narration audio, and captions with ffmpeg."""

import subprocess
from pathlib import Path


def probe_duration(path):
    """Return media duration in seconds using ffprobe."""
    result = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    return float(result.stdout.strip())


def build_mux_command(
    video,
    audio,
    output,
    video_duration,
    audio_duration,
    captions=None,
    burn_captions=False,
):
    """Build the ffmpeg command muxing video, audio, and optional burned captions."""
    final_duration = max(video_duration, audio_duration)
    filters = []
    if final_duration > video_duration:
        extra = final_duration - video_duration
        filters.append(f"[0:v]tpad=stop_mode=clone:stop_duration={extra:.3f}[v]")
    else:
        filters.append("[0:v]setsar=1[v]")
    video_label = "v"
    if burn_captions and captions:
        filters.append(f"[v]subtitles=filename='{_escape_filter_path(captions)}'[vout]")
        video_label = "vout"
    filters.append("[1:a]apad[a]")
    return [
        "ffmpeg",
        "-y",
        "-i",
        str(video),
        "-i",
        str(audio),
        "-filter_complex",
        ";".join(filters),
        "-map",
        f"[{video_label}]",
        "-map",
        "[a]",
        "-t",
        f"{final_duration:.3f}",
        "-c:v",
        "libx264",
        "-crf",
        "23",
        "-preset",
        "veryfast",
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        "-movflags",
        "+faststart",
        str(output),
    ]


def _escape_filter_path(path):
    return str(path).replace("\\", "/").replace("'", "\\'")


def mux(video, audio, output, captions=None, burn_captions=False):
    """Mux narration and optional burned captions into the final video."""
    command = build_mux_command(
        video,
        audio,
        output,
        video_duration=probe_duration(video),
        audio_duration=probe_duration(audio),
        captions=captions,
        burn_captions=burn_captions,
    )
    subprocess.run(command, check=True)
    return Path(output)
