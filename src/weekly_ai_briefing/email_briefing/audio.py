import functools
import subprocess
from dataclasses import dataclass
from pathlib import Path

import imageio_ffmpeg
import numpy as np
import onnxruntime
from kokoro_onnx import Kokoro

from weekly_ai_briefing.config import (
    MODEL_PATH,
    MP3_BITRATE_KBPS,
    PARAGRAPH_PAUSE_SECONDS,
    SENTENCE_PAUSE_SECONDS,
    VOICE,
    VOICES_PATH,
)
from weekly_ai_briefing.pronouncers import pronunciations, to_phonemes, usable_pronunciations
from weekly_ai_briefing.speech_check import SpeechChecker, best_takes, tokens

from .speech import markdown_to_speech_text, split_sentences


@dataclass(frozen=True)
class SpokenFlag:
    """A word that still sounded different from the text on the sentence's best take."""

    sentence: str
    expected: str
    heard: str
    sound: float


@functools.cache
def load_kokoro() -> Kokoro:
    for path in (MODEL_PATH, VOICES_PATH):
        if not path.exists():
            raise FileNotFoundError(f"{path} is missing; see 'Kokoro model files' in README.md")
    onnxruntime.set_default_logger_severity(3)  # the fp16 model warns once per graph node
    return Kokoro(str(MODEL_PATH), str(VOICES_PATH))


def make_checker() -> SpeechChecker:
    """A speech checker that phonemizes with the voice's own engine."""
    return SpeechChecker(lambda text: load_kokoro().tokenizer.phonemize(text, "en-us"))


def synthesize(
    units: list[tuple[str, bool]], pronounced: dict[str, str], checker: SpeechChecker | None = None
) -> tuple[np.ndarray, int, list[SpokenFlag]]:
    """Returns (mono float32 samples, sample rate, flags left on the final takes) for all sentences, in order.

    Each name in pronounced is spoken by its IPA instead of the engine's guess. With a checker, a sentence whose
    take has words that sound different from the text is voiced again (see speech_check.best_takes).
    """
    kokoro = load_kokoro()
    usable = usable_pronunciations(pronounced, kokoro.tokenizer.vocab)
    ipa_of = {" ".join(tokens(name)): ipa for name, ipa in usable.items()}
    rate = 0

    def say(text: str) -> np.ndarray:
        nonlocal rate
        phonemes = to_phonemes(text, usable, lambda part: kokoro.tokenizer.phonemize(part, "en-us"))
        samples, rate = kokoro.create(phonemes, voice=VOICE, lang="en-us", is_phonemes=True)
        return samples

    texts = [text for text, _ in units]
    if checker is None:
        takes, flags = [say(text) for text in texts], [[] for _ in texts]
    else:
        takes, flags = best_takes(texts, say, lambda batch, voiced: checker.check(batch, voiced, rate, ipa_of))
    parts: list[np.ndarray] = []
    for take, (_, ends_paragraph) in zip(takes, units):
        pause = PARAGRAPH_PAUSE_SECONDS if ends_paragraph else SENTENCE_PAUSE_SECONDS
        parts += [take, np.zeros(int(rate * pause), dtype=np.float32)]
    left = [
        SpokenFlag(text, flag.expected, flag.heard, flag.sound) for text, found in zip(texts, flags) for flag in found
    ]
    return np.concatenate(parts), rate, left


def encode_mp3(samples: np.ndarray, rate: int, mp3_path: Path) -> None:
    """Encodes samples as a mono CBR mp3 at MP3_BITRATE_KBPS."""
    pcm = (np.clip(samples, -1.0, 1.0) * 32767).astype("<i2").tobytes()  # cSpell: ignore tobytes
    subprocess.run(
        [
            imageio_ffmpeg.get_ffmpeg_exe(),
            "-y",
            "-loglevel",
            "error",
            "-f",
            "s16le",
            "-ar",
            str(rate),
            "-ac",
            "1",
            "-i",
            "pipe:0",
            "-codec:a",
            "libmp3lame",  # cSpell: ignore libmp
            "-b:a",
            f"{MP3_BITRATE_KBPS}k",
            str(mp3_path),
        ],
        input=pcm,
        check=True,
    )


def generate_mp3(
    markdown: str, mp3_path: Path, pronounced: dict[str, str] | None = None, checker: SpeechChecker | None = None
) -> list[SpokenFlag]:
    """Voices markdown into mp3_path and returns the words the checker still flags, if there is one.

    pronounced maps names to IPA, usually from the whole edition, so that a name marked
    in an earlier section is said the same way here; the markdown's own pronouncers are
    added to it.
    """
    pronounced = {**pronunciations(markdown), **(pronounced or {})}
    speech = markdown_to_speech_text(markdown)
    units = split_sentences(speech)
    print(f"Generating audio: {len(speech):,} chars in {len(units)} sentences...")
    samples, rate, flags = synthesize(units, pronounced, checker)
    encode_mp3(samples, rate, mp3_path)
    print(f"Saved {mp3_path} ({mp3_path.stat().st_size / 1e6:.1f} MB)")
    return flags
