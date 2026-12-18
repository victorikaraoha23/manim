"""Generate Manim scenes from topics with the Mistral API."""

import ast
import json
import os
import re
import urllib.request
from pathlib import Path

API_URL = "https://api.mistral.ai/v1/chat/completions"
DEFAULT_MODEL = "mistral-large-latest"
GENERATED_DIR = Path(__file__).resolve().parent / "generated"

PROMPT_TEMPLATE = """You write Manim Community edition scenes for a Tech & AI short-form explainer
channel. Every video is short-form: concise and engaging, with no filler.

Write a single Python file for this topic: "{topic}"

Content rules:
- Cover the topic comprehensively: what it is, how it works, the key terms or
  components, and one concrete example.
- Make it engaging and fun: use a casual tone and add a light joke or analogy
  in the on-screen text.
- Use a fun story or game-show format with a host character, not a tutorial
  structure. Include jokes and a surprising moment.
- Tell the whole story from beginning to end: hook, explanation, summary. Never
  end abruptly and never cut the explanation short.
- Keep it concise: use a handful of short beats with concise on-screen text
  instead of long sentences.

Technical rules:
- Start with `from manim import *` and define exactly one Scene subclass.
- Use Text mobjects only, never Tex or MathTex (no LaTeX on the rendering machine).
- Keep every mobject inside the frame and use a readable font size.
- Output only the Python code: no markdown fences, no explanation.
"""


def strip_code_fences(code):
    """Remove markdown code fences if the model added them."""
    match = re.fullmatch(r"\s*```(?:python)?\s*\n(.*?)\n```\s*", code, re.DOTALL)
    return match.group(1) if match else code


def scene_slug(topic):
    """Turn a topic into a file-name-safe slug."""
    slug = re.sub(r"[^a-z0-9]+", "_", topic.lower()).strip("_")
    return slug or "untitled"


def find_scene_class(code):
    """Return the name of the Scene subclass defined in the code."""
    tree = ast.parse(code)
    for node in tree.body:
        if isinstance(node, ast.ClassDef) and any(
            isinstance(base, ast.Name) and base.id == "Scene" for base in node.bases
        ):
            return node.name
    raise ValueError("No Scene subclass found in the generated code.")


def write_generated_scene(code, topic, out_dir):
    """Validate and write generated code to out_dir, returning the file path."""
    compile(code, f"<generated:{scene_slug(topic)}>", "exec")
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"{scene_slug(topic)}.py"
    path.write_text(code)
    return path


def generate_scene_code(topic, api_key=None, model=None):
    """Ask the Mistral API for Manim scene code about topic."""
    api_key = api_key or os.environ.get("MISTRAL_API_KEY")
    if not api_key:
        raise RuntimeError(
            "MISTRAL_API_KEY is not set. Set it to generate scenes with an LLM."
        )
    model = model or os.environ.get("MISTRAL_MODEL", DEFAULT_MODEL)
    payload = json.dumps(
        {
            "model": model,
            "messages": [
                {"role": "user", "content": PROMPT_TEMPLATE.format(topic=topic)}
            ],
            "temperature": 0.7,
        }
    ).encode()
    request = urllib.request.Request(
        API_URL,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
    )
    with urllib.request.urlopen(request, timeout=120) as response:
        result = json.loads(response.read())
    return strip_code_fences(result["choices"][0]["message"]["content"])
