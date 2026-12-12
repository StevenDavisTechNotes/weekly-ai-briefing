"""Voices speech text into mp3 files with Kokoro, retaking sentences the speech check flags."""

from dataclasses import dataclass
from pathlib import Path

import numpy as np

from weekly_ai_briefing.audio.ffmpeg import encode_mp3
from weekly_ai_briefing.audio.kokoro import load_kokoro, phonemize
from weekly_ai_briefing.audio.speech_check import SpeechChecker, best_takes, tokens
from weekly_ai_briefing.audio.speech_text import markdown_to_speech_text, split_sentences
from weekly_ai_briefing.config import (
    PARAGRAPH_PAUSE_SECONDS,
    SENTENCE_PAUSE_SECONDS,
    VOICE,
)
from weekly_ai_briefing.pronunciation.markup import pronunciations, to_phonemes, usable_pronunciations


@dataclass(frozen=True)
class SpokenFlag:
    """A word that still sounded different from the text on the sentence's best take."""

    sentence: str
    expected: str
    heard: str
    sound: float


def make_audio_checker() -> SpeechChecker:
    """A speech checker that phonemizes with the voice's own engine."""
    return SpeechChecker(phonemize)


def synthesize(
    units: list[tuple[str, bool]],
    pronounced: dict[str, str],
    checker: SpeechChecker | None = None,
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
        phonemes = to_phonemes(text, usable, phonemize)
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


def generate_mp3(
    markdown: str,
    mp3_path: Path,
    pronounced: dict[str, str] | None = None,
    checker: SpeechChecker | None = None,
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
