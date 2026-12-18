# Tech & AI animation pipeline

Create animated explainer videos about technology and AI with Manim. The pipeline
renders Manim scenes to MP4 files, with optional voiceover and captions.
Publishing is deliberately out of scope: you publish the videos yourself.

Videos are short-form: each one covers the topic from beginning to end with no
filler. There is no hard time limit, but scenes should stay concise. The
generation prompt enforces the same style for LLM-written scenes.
Narrations are casual and joke-friendly. Scenes use a fun story or game-show
format with a robot host, speech bubbles, typewriter titles, bouncy entrances,
confetti, and live data flow between elements.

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

3. Optional, for voiceover and LLM-generated scenes:

   ```bash
   pip install -r content_engine/requirements.txt
   export MISTRAL_API_KEY="..."
   export MISTRAL_MODEL="mistral-large-latest"  # optional override
   ```

   Voiceover uses [edge-tts](https://github.com/any1llc/edge-tts), which needs
   network access. The default voice is `en-US-AndrewMultilingualNeural` (male);
   pass `--voice` alone to use it, or `--voice <name>` for any other edge-tts
   voice, for example `en-US-EmmaMultilingualNeural` or `en-GB-SoniaNeural`.

## Usage

```bash
# List built-in scenes
python -m content_engine list

# Render a built-in scene (720p30 by default)
python -m content_engine render what-is-an-api

# Render any scene file (the Scene class is auto-detected)
python -m content_engine render example_scenes/explainer_neural_network.py

# Render with voiceover (default voice), burned-in captions, and an .srt sidecar
python -m content_engine render what-is-an-api --voice --captions

# Voiceover only, with a specific voice; captions are still written as .srt
python -m content_engine render what-is-an-api --voice en-US-EmmaMultilingualNeural

# Generate a new scene about a topic with the Mistral API
python -m content_engine generate "How transformers work"

# Full pipeline: generate, render, and add voiceover
python -m content_engine run "How transformers work" --voice --captions
```

Outputs:

- Silent render: `media/videos/<scene-file-stem>/<quality>/<SceneName>.mp4`
- Voiceover render: `<SceneName>_voiced.mp4` (narration muxed in, final frame
  held if the narration runs longer than the animation)
- Captions: `<SceneName>.srt` next to the video, plus burned-in captions when
  `--captions` is passed
- Narration audio: `<SceneName>_narration.mp3`
- LLM-generated scenes: `content_engine/generated/`

Quality flags: `l` = 480p15, `m` = 720p30 (default), `h` = 1080p60.

## Tests

```bash
python -m pytest content_engine/tests
```

## Publishing

Videos are saved as MP4 files with optional voice and captions only. Uploading
to YouTube or any other platform is intentionally not part of this tool. The
`.srt` sidecar can be uploaded as a subtitle track when you publish.
