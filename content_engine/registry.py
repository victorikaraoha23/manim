"""Registry of built-in Tech & AI explainer scenes."""

from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parent
REPO_ROOT = PACKAGE_ROOT.parent

BUILTIN_SCENES = {
    "what-is-an-api": {
        "file": PACKAGE_ROOT / "scenes" / "what_is_an_api.py",
        "scene": "WhatIsAnAPI",
        "title": "What Is an API?",
        "narration": (
            "An API, short for Application Programming Interface, is a messenger "
            "between apps. Your app sends a request through the API to a server, "
            "like asking for today's weather. The server sends the response back "
            "through the API, like seventy two degrees and sunny. APIs use HTTP "
            "methods: GET to read data, POST to create data, PUT to update data, "
            "and DELETE to remove data. Every response includes a status code, "
            "like 200 OK, 404 not found, or 401 unauthorized. And the data itself "
            "travels as JSON. So remember: apps send requests through APIs, and "
            "APIs deliver the responses back."
        ),
    },
    "how-ai-learns": {
        "file": PACKAGE_ROOT / "scenes" / "how_ai_learns.py",
        "scene": "HowAILearns",
        "title": "How AI Learns from Data",
        "narration": (
            "Training an AI starts with data. Batches of examples flow into the "
            "network, and the network makes a prediction. The prediction is "
            "compared with the correct answer, and the difference becomes the "
            "loss. The network then adjusts its weights to make the loss smaller. "
            "This loop repeats thousands of times, and step by step the AI gets "
            "better at making accurate predictions."
        ),
    },
}


def get_scene(name):
    """Look up a built-in scene by registry name."""
    if name not in BUILTIN_SCENES:
        choices = ", ".join(sorted(BUILTIN_SCENES))
        raise ValueError(f"Unknown scene '{name}'. Built-in scenes: {choices}.")
    return BUILTIN_SCENES[name]
