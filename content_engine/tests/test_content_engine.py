"""Tests for the content_engine pipeline (no rendering or network needed)."""

import subprocess

import pytest

from content_engine import generate, render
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


def test_max_duration_is_one_minute():
    assert render.MAX_DURATION_SECONDS == 60


def test_video_duration_seconds(monkeypatch, tmp_path):
    video = tmp_path / "video.mp4"
    video.write_bytes(b"video")

    def fake_run(command, **kwargs):
        return subprocess.CompletedProcess(command, 0, stdout="12.8\n", stderr="")

    monkeypatch.setattr(render.subprocess, "run", fake_run)
    assert render.video_duration_seconds(video) == 12.8


def test_video_duration_seconds_unavailable(monkeypatch, tmp_path):
    def fake_run(command, **kwargs):
        raise FileNotFoundError(command[0])

    monkeypatch.setattr(render.subprocess, "run", fake_run)
    assert render.video_duration_seconds(tmp_path / "video.mp4") is None
