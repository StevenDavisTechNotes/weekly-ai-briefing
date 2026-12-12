"""Transcribes speech with faster-whisper (large-v3, from the local Hugging Face cache)."""

from typing import Any

import numpy as np

MODEL_NAME = "large-v3"


def load_model() -> Any:
    from faster_whisper import WhisperModel  # imported late: it is slow to load and only a transcription needs it

    print(f"Loading {MODEL_NAME}...")
    return WhisperModel(MODEL_NAME, device="cpu", compute_type="int8", local_files_only=True)


def transcribe_samples(model: Any, samples: np.ndarray) -> list[tuple[str, float]]:
    """Every word Whisper hears in 16 kHz mono samples, with its start second.

    No prompt or hotwords: on this edition, hotwords of the lexicon names made Whisper drop words and invent names
    ("qedrobots"), and tripled the time. Whether the voice said a word right is judged by sound (sound_match), not by
    spelling.
    """
    segments, _ = model.transcribe(
        samples,
        language="en",
        beam_size=1,
        word_timestamps=True,
        condition_on_previous_text=False,
        vad_filter=False,
    )
    return [(word.word, float(word.start)) for segment in segments for word in segment.words or []]
