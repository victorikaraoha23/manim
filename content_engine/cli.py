"""Command line interface for the Tech & AI animation pipeline."""

import argparse
import sys

from . import generate, render
from .registry import BUILTIN_SCENES


def build_parser():
    parser = argparse.ArgumentParser(
        prog="content_engine",
        description="Create Tech & AI animated explainer videos with Manim.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("list", help="List built-in explainer scenes.")

    render_parser = subparsers.add_parser(
        "render", help="Render a built-in scene or a scene file to MP4."
    )
    render_parser.add_argument(
        "scene", help="Built-in scene name or path to a .py scene file."
    )
    render_parser.add_argument(
        "--class",
        dest="scene_class",
        default=None,
        help="Scene class name (auto-detected for single-scene files).",
    )
    render_parser.add_argument(
        "--quality", choices=sorted(render.QUALITY_FLAGS), default="m"
    )

    generate_parser = subparsers.add_parser(
        "generate", help="Generate a scene from a topic with the Mistral API."
    )
    generate_parser.add_argument("topic")
    generate_parser.add_argument("--model", default=None)

    run_parser = subparsers.add_parser(
        "run", help="Generate a scene from a topic and render it to MP4."
    )
    run_parser.add_argument("topic")
    run_parser.add_argument("--model", default=None)
    run_parser.add_argument(
        "--quality", choices=sorted(render.QUALITY_FLAGS), default="m"
    )
    return parser


def warn_if_over_limit(video):
    """Warn when a rendered video exceeds the short-form duration limit."""
    duration = render.video_duration_seconds(video)
    if duration is not None and duration > render.MAX_DURATION_SECONDS:
        print(
            f"warning: {video.name} lasts {duration:.0f}s, over the 60s limit",
            file=sys.stderr,
        )


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        if args.command == "list":
            for name, entry in sorted(BUILTIN_SCENES.items()):
                print(f"{name}: {entry['title']} ({entry['scene']})")
            return 0
        if args.command == "render":
            scene_file, scene_name = render.resolve_scene(args.scene, args.scene_class)
            video = render.render_scene(scene_file, scene_name, quality=args.quality)
            warn_if_over_limit(video)
            print(f"Video ready: {video}")
            return 0
        if args.command == "generate":
            code = generate.generate_scene_code(args.topic, model=args.model)
            path = generate.write_generated_scene(
                code, args.topic, generate.GENERATED_DIR
            )
            print(f"Scene written: {path}")
            print(f"Render it with: python -m content_engine render {path}")
            return 0
        if args.command == "run":
            code = generate.generate_scene_code(args.topic, model=args.model)
            scene_file = generate.write_generated_scene(
                code, args.topic, generate.GENERATED_DIR
            )
            scene_name = generate.find_scene_class(code)
            video = render.render_scene(scene_file, scene_name, quality=args.quality)
            warn_if_over_limit(video)
            print(f"Video ready: {video}")
            return 0
    except (RuntimeError, ValueError, FileNotFoundError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    return 1
