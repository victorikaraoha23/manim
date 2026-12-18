"""Narration scripts for scenes."""

import ast
from pathlib import Path

from .registry import BUILTIN_SCENES


def extract_text_literals(code):
    """Return Text("...") string literals in source order."""
    tree = ast.parse(code)
    found = [
        (node.lineno, node.args[0].value)
        for node in ast.walk(tree)
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "Text"
            and node.args
            and isinstance(node.args[0], ast.Constant)
            and isinstance(node.args[0].value, str)
        )
    ]
    found.sort(key=lambda item: item[0])
    return [text for _, text in found]


def narration_for_scene(scene_file):
    """Curated narration for built-in scenes, else text extracted from source."""
    scene_file = Path(scene_file).resolve()
    for entry in BUILTIN_SCENES.values():
        if Path(entry["file"]).resolve() == scene_file and entry.get("narration"):
            return entry["narration"]
    return " ".join(extract_text_literals(scene_file.read_text()))
