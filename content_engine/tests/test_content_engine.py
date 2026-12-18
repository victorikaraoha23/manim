"""Tests for the content_engine pipeline (no rendering or network needed)."""

import pytest

from content_engine import generate, mux, narration, render, voice
from content_engine.cli import build_parser, main
from content_engine.registry import BUILTIN_SCENES


def test_builtin_scene_files_exist():
    assert BUILTIN_SCENES
    for entry in BUILTIN_SCENES.values():
        assert entry["file"].exists()
        assert entry["scene"]
        assert entry["title"]


def test_scene_slug():
    assert generate.scene_slug("How Transformers Work!") == "how_transformers_work"
    assert generate.scene_slug("!!!") == "untitled"


def test_strip_code_fences():
    assert generate.strip_code_fences("```python\nx = 1\n```") == "x = 1"
    assert generate.strip_code_fences("x = 1") == "x = 1"


def test_find_scene_class():
    code = (
        "from manim import *\n\n"
        "class Demo(Scene):\n"
        "    def construct(self):\n"
        "        pass\n"
    )
    assert generate.find_scene_class(code) == "Demo"


def test_find_scene_class_requires_scene_subclass():
    with pytest.raises(ValueError):
        generate.find_scene_class("x = 1\n")


def test_write_generated_scene_rejects_invalid_python(tmp_path):
    with pytest.raises(SyntaxError):
        generate.write_generated_scene("def broken(:", "topic", tmp_path)


def test_write_generated_scene_writes_slugged_file(tmp_path):
    path = generate.write_generated_scene("x = 1\n", "My Topic!", tmp_path)
    assert path.name == "my_topic.py"
    assert path.read_text() == "x = 1\n"


def test_generate_scene_code_requires_api_key(monkeypatch):
    monkeypatch.delenv("MISTRAL_API_KEY", raising=False)
    with pytest.raises(RuntimeError):
        generate.generate_scene_code("some topic")


def test_build_render_command():
    command = render.build_render_command("scene.py", "MyScene", quality="h")
    assert "-qh" in command
    assert command[-2:] == ["scene.py", "MyScene"]


def test_build_render_command_rejects_unknown_quality():
    with pytest.raises(ValueError):
        render.build_render_command("scene.py", "MyScene", quality="x")


def test_resolve_scene_by_name():
    scene_file, scene_name = render.resolve_scene("what-is-an-api")
    assert scene_name == "WhatIsAnAPI"
    assert scene_file.name == "what_is_an_api.py"


def test_resolve_scene_by_path(tmp_path):
    scene_file = tmp_path / "demo.py"
    scene_file.write_text("from manim import *\n\nclass Demo(Scene):\n    pass\n")
    resolved_file, resolved_name = render.resolve_scene(str(scene_file))
    assert resolved_name == "Demo"
    assert resolved_file == scene_file


def test_resolve_scene_unknown_name():
    with pytest.raises(ValueError):
        render.resolve_scene("does-not-exist")


def test_parser_defaults():
    args = build_parser().parse_args(["render", "what-is-an-api"])
    assert args.quality == "m"
    assert args.voice is None
    assert args.captions is False
    args = build_parser().parse_args(["run", "some topic"])
    assert args.quality == "m"


def test_parser_rejects_invalid_quality():
    with pytest.raises(SystemExit):
        build_parser().parse_args(["render", "what-is-an-api", "--quality", "x"])


def test_list_command(capsys):
    assert main(["list"]) == 0
    out = capsys.readouterr().out
    assert "what-is-an-api" in out
    assert "What Is an API?" in out


def test_extract_text_literals_in_source_order():
    code = 'a = Text("second", font_size=32)\nb = Text("first", font_size=32)\n'
    assert narration.extract_text_literals(code) == ["second", "first"]


def test_narration_for_builtin_uses_curated_script():
    entry = BUILTIN_SCENES["what-is-an-api"]
    text = narration.narration_for_scene(entry["file"])
    assert "Application Programming Interface" in text


def test_ai_training_scene_registered():
    entry = BUILTIN_SCENES["how-ai-learns"]
    assert entry["scene"] == "HowAILearns"
    assert "loss" in narration.narration_for_scene(entry["file"]).lower()


def test_narration_for_scene_file_falls_back_to_source(tmp_path):
    scene_file = tmp_path / "demo.py"
    scene_file.write_text('x = Text("Hello there", font_size=32)\n')
    assert narration.narration_for_scene(scene_file) == "Hello there"


def test_format_timestamp():
    assert voice.format_timestamp(0) == "00:00:00,000"
    assert voice.format_timestamp(65.5) == "00:01:05,500"


def test_build_srt():
    srt = voice.build_srt([(0.0, 2.0, "Hello world")])
    assert "00:00:00,000 --> 00:00:02,000" in srt
    assert "Hello world" in srt


def test_cues_from_words_groups_by_size():
    words = [
        {"start": float(i), "end": float(i) + 0.5, "text": f"w{i}"} for i in range(10)
    ]
    cues = voice.cues_from_words(words, max_words=7, max_seconds=100)
    assert len(cues) == 2
    assert cues[0][2] == "w0 w1 w2 w3 w4 w5 w6"
    assert cues[1][2] == "w7 w8 w9"


def test_cues_from_text_covers_duration():
    text = " ".join(f"w{i}" for i in range(10))
    cues = voice.cues_from_text(text, 10.0, max_words=7)
    assert cues[-1][1] == 10.0
    assert cues[0][2].startswith("w0")


def test_build_mux_command_pads_to_longer_audio():
    command = mux.build_mux_command("in.mp4", "audio.mp3", "out.mp4", 10.0, 12.0)
    joined = " ".join(command)
    assert "tpad" in joined
    assert "apad" in joined


def test_build_mux_command_burns_captions():
    command = mux.build_mux_command(
        "in.mp4",
        "audio.mp3",
        "out.mp4",
        12.0,
        10.0,
        captions="cap.srt",
        burn_captions=True,
    )
    assert "subtitles=" in " ".join(command)


def test_parser_voice_and_captions_flags():
    args = build_parser().parse_args(
        ["render", "what-is-an-api", "--voice", "en-US-AriaNeural", "--captions"]
    )
    assert args.voice == "en-US-AriaNeural"
    assert args.captions is True


def test_voice_flag_without_value_uses_default():
    args = build_parser().parse_args(["render", "what-is-an-api", "--voice"])
    assert args.voice == "en-US-AndrewMultilingualNeural"
    assert args.voice == voice.DEFAULT_VOICE


def test_captions_require_voice(capsys):
    assert main(["render", "what-is-an-api", "--captions"]) == 1
    assert "--captions requires --voice" in capsys.readouterr().err
