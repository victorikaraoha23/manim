"""Text-to-speech narration and SRT caption generation."""

import asyncio
import time

DEFAULT_VOICE = "en-US-AndrewMultilingualNeural"
TICKS_PER_SECOND = 10_000_000


def synthesize_speech(text, voice, audio_path, rate="+0%", attempts=3):
    """Synthesize narration to an MP3 and return word boundary timings."""
    try:
        import edge_tts
    except ImportError as error:
        raise RuntimeError(
            "edge-tts is required for voiceover. "
            "Install it with: pip install -r content_engine/requirements.txt"
        ) from error

    async def synthesize():
        communicate = edge_tts.Communicate(
            text, voice, rate=rate, boundary="WordBoundary"
        )
        words = []
        with open(audio_path, "wb") as audio_file:
            async for chunk in communicate.stream():
                if chunk["type"] == "audio":
                    audio_file.write(chunk["data"])
                elif chunk["type"] == "WordBoundary":
                    words.append(
                        {
                            "start": chunk["offset"] / TICKS_PER_SECOND,
                            "end": (chunk["offset"] + chunk["duration"])
                            / TICKS_PER_SECOND,
                            "text": chunk["text"],
                        }
                    )
        return words

    last_error = None
    for attempt in range(attempts):
        try:
            return asyncio.run(synthesize())
        except edge_tts.exceptions.EdgeTTSException as error:
            last_error = error
            if attempt + 1 < attempts:
                time.sleep(5 * (attempt + 1))
    raise RuntimeError(
        f"Speech synthesis failed after {attempts} attempts: {last_error}"
    ) from last_error


def format_timestamp(seconds):
    """Format seconds as an SRT timestamp."""
    milliseconds = int(round(seconds * 1000))
    hours, milliseconds = divmod(milliseconds, 3_600_000)
    minutes, milliseconds = divmod(milliseconds, 60_000)
    secs, milliseconds = divmod(milliseconds, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{milliseconds:03d}"


def build_srt(cues):
    """Build SRT content from (start, end, text) cues."""
    blocks = []
    for index, (start, end, text) in enumerate(cues, start=1):
        blocks.append(
            f"{index}\n{format_timestamp(start)} --> {format_timestamp(end)}\n{text}\n"
        )
    return "\n".join(blocks)


def cues_from_words(words, max_words=7, max_seconds=4.0):
    """Group word boundary timings into caption cues."""
    cues = []
    current = []
    for word in words:
        if current and (
            len(current) >= max_words
            or word["start"] - current[0]["start"] > max_seconds
        ):
            cues.append(_cue(current))
            current = []
        current.append(word)
    if current:
        cues.append(_cue(current))
    return cues


def _cue(words):
    return (
        words[0]["start"],
        words[-1]["end"],
        " ".join(word["text"] for word in words),
    )


def cues_from_text(text, duration, max_words=7):
    """Fallback cues spread evenly over the audio duration."""
    words = text.split()
    cues = []
    for index in range(0, len(words), max_words):
        chunk = words[index : index + max_words]
        start = duration * index / len(words)
        end = duration * min(index + max_words, len(words)) / len(words)
        cues.append((start, end, " ".join(chunk)))
    return cues
