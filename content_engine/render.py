"""Render Manim scene files to MP4 videos."""

import subprocess
import sys
from pathlib import Path

from . import generate
from .registry import REPO_ROOT, get_scene

QUALITY_FLAGS = {"l": "480p15", "m": "720p30", "h": "1080p60"}
MAX_DURATION_SECONDS = 60


def build_render_command(scene_file, scene_name, quality="m"):
    """Build the manim CLI command for rendering a scene."""
    if quality not in QUALITY_FLAGS:
        choices = ", ".join(sorted(QUALITY_FLAGS))
        raise ValueError(f"Unknown quality '{quality}'. Choose from: {choices}.")
    return [
        sys.executable,
        "-m",
        "manim",
        f"-q{quality}",
        str(scene_file),
        scene_name,
    ]


def resolve_scene(spec, scene_class=None):
    """Resolve a registry name or .py path to a (file, scene name) pair."""
    path = Path(spec)
    if path.suffix == ".py":
        if not path.exists():
            raise FileNotFoundError(f"Scene file not found: {path}")
        name = scene_class or generate.find_scene_class(path.read_text())
        return path, name
    entry = get_scene(spec)
    return Path(entry["file"]), entry["scene"]


def render_scene(scene_file, scene_name, quality="m", repo_root=REPO_ROOT):
    """Render a scene and return the path of the resulting MP4."""
    scene_file = Path(scene_file)
    command = build_render_command(scene_file, scene_name, quality)
    subprocess.run(command, cwd=repo_root, check=True)
    video_dir = Path(repo_root) / "media" / "videos" / scene_file.stem
    expected = video_dir / QUALITY_FLAGS[quality] / f"{scene_name}.mp4"
    if expected.exists():
        return expected
    candidates = list(video_dir.glob(f"*/{scene_name}.mp4"))
    if not candidates:
        raise FileNotFoundError(f"No MP4 found under {video_dir} after rendering.")
    return candidates[-1]


def video_duration_seconds(video_path):
    """Return the video duration in seconds via ffprobe, or None if unavailable."""
    command = [
        "ffprobe",
        "-v",
        "error",
        "-show_entries",
        "format=duration",
        "-of",
        "default=noprint_wrappers=1:nokey=1",
        str(video_path),
    ]
    try:
        result = subprocess.run(command, capture_output=True, text=True, check=True)
        return float(result.stdout.strip())
    except (FileNotFoundError, subprocess.CalledProcessError, ValueError):
        return None
