"""Registry of built-in Tech & AI explainer scenes."""

from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parent
REPO_ROOT = PACKAGE_ROOT.parent

BUILTIN_SCENES = {
    "what-is-an-api": {
        "file": PACKAGE_ROOT / "scenes" / "what_is_an_api.py",
        "scene": "WhatIsAnAPI",
        "title": "What Is an API?",
    },
}


def get_scene(name):
    """Look up a built-in scene by registry name."""
    if name not in BUILTIN_SCENES:
        choices = ", ".join(sorted(BUILTIN_SCENES))
        raise ValueError(f"Unknown scene '{name}'. Built-in scenes: {choices}.")
    return BUILTIN_SCENES[name]
