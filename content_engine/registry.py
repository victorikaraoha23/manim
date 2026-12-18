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
            "Why did the app go to the restaurant? Because it had a request! Okay, "
            "serious answer: an API, or Application Programming Interface, is like "
            "a waiter. You, the app, are the customer. You send a request, like "
            "today's weather, and the waiter carries it to the kitchen, the server. "
            "The kitchen cooks up a response, like seventy two degrees and sunny, "
            "and the waiter brings it back. HTTP methods? Those are just menu "
            "options. And when the kitchen says we don't have that dish... that's "
            "a 404. ID please... that's a 401. The data comes back as JSON, "
            "basically the receipt. So APIs are just waiters for software. Apps "
            "send requests, APIs deliver responses. Now you know!"
        ),
    },
    "how-ai-learns": {
        "file": PACKAGE_ROOT / "scenes" / "how_ai_learns.py",
        "scene": "HowAILearns",
        "title": "How AI Learns from Data",
        "narration": (
            "Welcome to the guessing game! How does AI learn? It guesses. You show "
            "it a ton of examples, it guesses, and then you tell it: right or "
            "wrong? The difference is the loss, basically how wrong the AI is. "
            "Wrong? It nudges its weights and tries again. Right? Confetti time! "
            "Thousands of guesses later, it stops guessing and starts knowing "
            "things. Or at least, that's the dream. That's how AI learns: guess, "
            "check, adjust, repeat!"
        ),
    },
}


def get_scene(name):
    """Look up a built-in scene by registry name."""
    if name not in BUILTIN_SCENES:
        choices = ", ".join(sorted(BUILTIN_SCENES))
        raise ValueError(f"Unknown scene '{name}'. Built-in scenes: {choices}.")
    return BUILTIN_SCENES[name]
