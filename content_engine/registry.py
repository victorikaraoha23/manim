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
            "Ever wondered how your weather app knows the forecast? That's an API "
            "at work. An API, or Application Programming Interface, is like a "
            "waiter in a restaurant. You, the app, are the customer. You send a "
            "request, like asking for today's weather, and the API, the waiter, "
            "carries it to the server, the kitchen. The kitchen sends the response "
            "back, like seventy two degrees and sunny. HTTP methods are basically "
            "menu options: GET to read data, POST to create, PUT to update, DELETE "
            "to remove. And status codes? 200 OK means the food is here, 404 not "
            "found means that dish doesn't exist, and 401 unauthorized means show "
            "your ID. The data itself travels as JSON, basically the receipt. So "
            "APIs are just waiters for software: apps send requests, and APIs "
            "deliver the responses back."
        ),
    },
    "how-ai-learns": {
        "file": PACKAGE_ROOT / "scenes" / "how_ai_learns.py",
        "scene": "HowAILearns",
        "title": "How AI Learns from Data",
        "narration": (
            "So how does AI actually learn? It's basically a very expensive "
            "guessing game. Batches of examples flow into the network, and it "
            "makes a prediction. Then we compare: was it right or wrong? The "
            "difference is called the loss, basically how wrong the AI is. If it "
            "guessed wrong, it nudges its internal weights a little and tries "
            "again. Thousands of times. Eventually it stops guessing and starts "
            "actually knowing things. Or at least, that's the dream."
        ),
    },
}


def get_scene(name):
    """Look up a built-in scene by registry name."""
    if name not in BUILTIN_SCENES:
        choices = ", ".join(sorted(BUILTIN_SCENES))
        raise ValueError(f"Unknown scene '{name}'. Built-in scenes: {choices}.")
    return BUILTIN_SCENES[name]
