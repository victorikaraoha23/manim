# Tech & AI animation pipeline

Create animated explainer videos about technology and AI with Manim. The pipeline
renders Manim scenes to MP4 files. Publishing is deliberately out of scope: you
publish the videos yourself.

## Setup

1. Install the Manim system dependencies (Debian/Ubuntu):

   ```bash
   sudo apt-get install pkg-config libcairo2-dev libpango1.0-dev ffmpeg fonts-dejavu-core
   ```

   LaTeX is not required: every scene uses `Text` mobjects instead of `Tex`.

2. Install Manim from this repository:

   ```bash
   pip install -e .
   ```

3. Optional, for LLM-generated scenes:

   ```bash
   export MISTRAL_API_KEY="..."
   export MISTRAL_MODEL="mistral-large-latest"  # optional override
   ```

## Usage

```bash
# List built-in scenes
python -m content_engine list

# Render a built-in scene (720p30 by default)
python -m content_engine render what-is-an-api

# Render any scene file (the Scene class is auto-detected)
python -m content_engine render example_scenes/explainer_neural_network.py

# Generate a new scene about a topic with the Mistral API
python -m content_engine generate "How transformers work"

# Full pipeline: generate, then render
python -m content_engine run "How transformers work" --quality h
```

Videos are written to `media/videos/<scene-file-stem>/<quality>/<SceneName>.mp4`.
LLM-generated scenes are written to `content_engine/generated/`.

Quality flags: `l` = 480p15, `m` = 720p30 (default), `h` = 1080p60.

Every video follows short-form rules: it covers the topic from beginning to end
and stays within 60 seconds. The CLI prints a warning when a render exceeds the
limit, and the generation prompt enforces the same rules for LLM-written scenes.

## Tests

```bash
python -m pytest content_engine/tests
```

## Publishing

Videos are saved as MP4 files only. Uploading to YouTube or any other platform is
intentionally not part of this tool.
