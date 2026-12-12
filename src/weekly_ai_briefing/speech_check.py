"""Checks synthesized speech by transcribing it back to text and comparing sounds.

Whisper (faster-whisper large-v3, from the local Hugging Face cache) transcribes the voiced sentences. Each mismatch
with the expected words is scored by phonemes: the voice's phonemes for the expected words (the IPA of a pronounced
name, the engine's phonemes otherwise) against the engine's phonemes for what Whisper wrote. A mismatch scoring below
SOUND_MATCH is a flag. A flag is only a hint: in a listening test, 4 of 29 flags were real mispronunciations. The
retake loop (best_takes) therefore voices a flagged sentence again, up to RETAKES times, and keeps the take with the
fewest flags; what still flags is reported, not acted on.

Whisper is imported only when a transcription is made.
"""

import bisect
import difflib
import re
import subprocess
import unicodedata
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import Any

import imageio_ffmpeg
import numpy as np

WHISPER_RATE = 16000
MODEL_NAME = "large-v3"
SOUND_MATCH = 0.85  # a heard phrase at least this similar in phonemes to the spoken one is "the same sound"
MAX_EXPECTED_SPAN = 3  # a mismatch spans at most this many expected words ...
MAX_HEARD_SPAN = 4  # ... and this many heard words; a longer one is an alignment breakdown
MIN_FLAGGED_WORD_LETTERS = 4  # a mismatch of only shorter words ("us", "a", "to") is Whisper's noise
RETAKES = 3
CHECK_GAP_SECONDS = 0.4  # silence between sentences in a transcribed batch
NUMBER_WORDS = frozenset(
    [
        "billion",
        "dollar",
        "dollars",
        "eight",
        "eighteen",
        "eighty",
        "eleven",
        "fifteen",
        "fifty",
        "five",
        "forty",
        "four",
        "fourteen",
        "hundred",
        "million",
        "nine",
        "nineteen",
        "ninety",
        "one",
        "percent",
        "point",
        "seven",
        "seventeen",
        "seventy",
        "six",
        "sixteen",
        "sixty",
        "ten",
        "thirteen",
        "thirty",
        "thousand",
        "three",
        "trillion",
        "twelve",
        "twenty",
        "two",
        "zero",
    ]
)


@dataclass(frozen=True)
class Flag:
    expected: str
    heard: str
    sound: float


def tokens(text: str) -> list[str]:
    """Lowercase words without accents, possessives, digits and number words."""
    folded = unicodedata.normalize("NFKD", text.lower().replace("’", "'"))
    plain = "".join(char for char in folded if not unicodedata.combining(char))
    found = (word.removesuffix("'s") for word in re.findall(r"[a-z0-9]+(?:'[a-z]+)?", plain))
    return [word for word in found if word not in NUMBER_WORDS and not any(char.isdigit() for char in word)]


def heard_tokens(words: Sequence[tuple[str, float]]) -> list[tuple[str, float]]:
    """Each transcribed word as zero or more tokens, each with the word's start time."""
    return [(token, start) for word, start in words for token in tokens(word)]


def sound_match(expected: str, heard: str, ipa_of: dict[str, str], phonemize: Callable[[str], str]) -> float:
    """How alike the sounds the voice was given for the expected words and the sounds of what Whisper heard are, 0 to 1.

    The voice says a pronounced name by its IPA and anything else by the engine's phonemes; the heard words are
    phonemized by the engine too. Stress, length and spaces are ignored.
    """
    if heard == "(nothing)":
        return 0.0
    spoken = ipa_of.get(expected) or phonemize(expected)

    def bare(phonemes: str) -> str:
        return re.sub(r"[ˈˌː\s]", "", phonemes)

    return difflib.SequenceMatcher(None, bare(spoken), bare(phonemize(heard))).ratio()


def aligned_mismatches(
    expected: list[str], heard: list[tuple[str, float]], ipa_of: dict[str, str], phonemize: Callable[[str], str]
) -> list[tuple[int, int, str, float]]:
    """(first, end, heard words, sound match) for each mismatch short enough to be a word-level difference."""
    heard_words = [word for word, _ in heard]
    found = []
    for kind, i1, i2, j1, j2 in difflib.SequenceMatcher(None, expected, heard_words, autojunk=False).get_opcodes():
        if kind in ("replace", "delete") and i2 - i1 <= MAX_EXPECTED_SPAN and j2 - j1 <= MAX_HEARD_SPAN:
            said = " ".join(heard_words[j1:j2]) or "(nothing)"
            found.append((i1, i2, said, sound_match(" ".join(expected[i1:i2]), said, ipa_of, phonemize)))
    return found


def load_model() -> Any:
    from faster_whisper import WhisperModel  # imported late: it is slow to load and only a transcription needs it

    print(f"Loading {MODEL_NAME}...")
    return WhisperModel(MODEL_NAME, device="cpu", compute_type="int8", local_files_only=True)


def whisper_samples(samples: np.ndarray, rate: int) -> np.ndarray:
    """Mono float32 samples at Whisper's rate; faster-whisper 1.2.1's own decoder does not run with av 19."""
    command = [
        imageio_ffmpeg.get_ffmpeg_exe(),
        "-loglevel",
        "error",
        "-f",
        "f32le",
        "-ar",
        str(rate),
        "-ac",
        "1",
        "-i",
        "pipe:0",
        "-f",
        "f32le",
        "-ac",
        "1",
        "-ar",
        str(WHISPER_RATE),
        "pipe:1",
    ]
    output = subprocess.run(command, input=samples.astype("<f4").tobytes(), capture_output=True, check=True).stdout
    return np.frombuffer(output, dtype=np.float32)


class SpeechChecker:
    """Transcribes batches of voiced sentences and flags the words that sound different from the text."""

    def __init__(self, phonemize: Callable[[str], str]) -> None:
        self.phonemize = phonemize
        self.model: Any = None

    def transcribe(self, samples: np.ndarray) -> list[tuple[str, float]]:
        """Every word Whisper hears, with its start second; no prompt, so the spelling is not suggested to it."""
        self.model = self.model or load_model()
        segments, _ = self.model.transcribe(
            samples,
            language="en",
            beam_size=1,
            word_timestamps=True,
            condition_on_previous_text=False,
            vad_filter=False,
        )
        return [(word.word, float(word.start)) for segment in segments for word in segment.words or []]

    def check(self, texts: list[str], takes: list[np.ndarray], rate: int, ipa_of: dict[str, str]) -> list[list[Flag]]:
        """The flags of each sentence, from one transcription of all the takes in order."""
        gap = np.zeros(int(rate * CHECK_GAP_SECONDS), dtype=np.float32)
        audio = np.concatenate([part for take in takes for part in (take, gap)])
        per_text = [tokens(text) for text in texts]
        starts = [0]
        for words in per_text:
            starts.append(starts[-1] + len(words))
        expected = [word for words in per_text for word in words]
        heard = heard_tokens(self.transcribe(whisper_samples(audio, rate)))
        flags: list[list[Flag]] = [[] for _ in texts]
        for first, end, said, score in aligned_mismatches(expected, heard, ipa_of, self.phonemize):
            if score < SOUND_MATCH and any(len(word) >= MIN_FLAGGED_WORD_LETTERS for word in expected[first:end]):
                flags[bisect.bisect_right(starts, first) - 1].append(Flag(" ".join(expected[first:end]), said, score))
        return flags


def best_takes(
    texts: list[str],
    say: Callable[[str], np.ndarray],
    check: Callable[[list[str], list[np.ndarray]], list[list[Flag]]],
    retakes: int = RETAKES,
) -> tuple[list[np.ndarray], list[list[Flag]]]:
    """Voices each text, then voices the flagged ones again up to `retakes` times, keeping each text's best take.

    The best take has the fewest flags; an equal take does not replace the earlier one. Returns the takes and the
    flags that remain on them.
    """
    takes = [say(text) for text in texts]
    flags = check(texts, takes)
    for _ in range(retakes):
        pending = [index for index, found in enumerate(flags) if found]
        if not pending:
            break
        again = [say(texts[index]) for index in pending]
        again_flags = check([texts[index] for index in pending], again)
        for index, take, found in zip(pending, again, again_flags):
            if len(found) < len(flags[index]):
                takes[index], flags[index] = take, found
    return takes, flags
