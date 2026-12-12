"""The Kokoro speech engine: model loading and its phonemizer."""

import functools

import onnxruntime
from kokoro_onnx import Kokoro

from weekly_ai_briefing.config import MODEL_PATH, VOICES_PATH


@functools.cache
def load_kokoro() -> Kokoro:
    for path in (MODEL_PATH, VOICES_PATH):
        if not path.exists():
            raise FileNotFoundError(f"{path} is missing; see 'Kokoro model files' in README.md")
    onnxruntime.set_default_logger_severity(3)  # the fp16 model warns once per graph node
    return Kokoro(str(MODEL_PATH), str(VOICES_PATH))


def phonemize(text: str) -> str:
    """The engine's own phonemes for text."""
    return load_kokoro().tokenizer.phonemize(text, "en-us")
