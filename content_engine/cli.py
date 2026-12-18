"""Command line interface for the Tech & AI animation pipeline."""

import argparse
import sys

from . import generate, mux, narration, render, voice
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
    render_parser.add_argument(
        "--voice",
        nargs="?",
        const=voice.DEFAULT_VOICE,
        default=None,
        metavar="VOICE",
        help="Narration voice; pass alone for the default en-US-EmmaMultilingualNeural.",
    )
    render_parser.add_argument(
        "--captions",
        action="store_true",
        help="Burn captions into the video and write an .srt file. Requires --voice.",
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
    run_parser.add_argument(
        "--voice",
        nargs="?",
        const=voice.DEFAULT_VOICE,
        default=None,
        metavar="VOICE",
        help="Narration voice; pass alone for the default en-US-EmmaMultilingualNeural.",
    )
    run_parser.add_argument(
        "--captions",
        action="store_true",
        help="Burn captions into the video and write an .srt file. Requires --voice.",
    )
    return parser


def add_voiceover(video, scene_file, voice_name, burn_captions):
    """Add narration audio and captions to a rendered video."""
    text = narration.narration_for_scene(scene_file)
    audio_path = video.with_name(f"{video.stem}_narration.mp3")
    words = voice.synthesize_speech(text, voice_name, audio_path)
    if words:
        cues = voice.cues_from_words(words)
    else:
        cues = voice.cues_from_text(text, mux.probe_duration(audio_path))
    srt_path = video.with_suffix(".srt")
    srt_path.write_text(voice.build_srt(cues))
    output = video.with_name(f"{video.stem}_voiced.mp4")
    mux.mux(
        video,
        audio_path,
        output,
        captions=srt_path,
        burn_captions=burn_captions,
    )
    return output, srt_path


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        if args.command == "list":
            for name, entry in sorted(BUILTIN_SCENES.items()):
                print(f"{name}: {entry['title']} ({entry['scene']})")
            return 0
        if args.command in {"render", "run"} and args.captions and not args.voice:
            raise ValueError("--captions requires --voice")
        if args.command == "render":
            scene_file, scene_name = render.resolve_scene(args.scene, args.scene_class)
            video = render.render_scene(scene_file, scene_name, quality=args.quality)
        else:
            code = generate.generate_scene_code(args.topic, model=args.model)
            scene_file = generate.write_generated_scene(
                code, args.topic, generate.GENERATED_DIR
            )
            scene_name = generate.find_scene_class(code)
            video = render.render_scene(scene_file, scene_name, quality=args.quality)
        if args.voice:
            output, srt_path = add_voiceover(
                video, scene_file, args.voice, args.captions
            )
            print(f"Video ready: {output}")
            print(f"Captions: {srt_path}")
        else:
            print(f"Video ready: {video}")
        return 0
    except (RuntimeError, ValueError, FileNotFoundError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
