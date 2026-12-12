"""Experiment: finds words the speech engine says wrongly, by transcribing the audio back to text.

An edition's html page names one mp3 per voiced section. This script takes the words of each section from the page,
transcribes the section's mp3 with faster-whisper (large-v3, from the local Hugging Face cache), aligns the
transcript with the page's words, and reports the words that are heard as something else again and again.

A mismatch can be the transcriber's spelling or error rather than the voice's. The report therefore shows the miss
rate of common, clearly spoken words (the measure's noise floor), flags mismatches whose spelling is close to the
expected word ("near"), and, for every mismatch, compares sounds: the voice's phonemes for the expected words (the
lexicon's IPA for a name, the engine's phonemes otherwise) against the engine's phonemes for what Whisper wrote.
Only mismatches that also sound different ("Sounds different") are candidates for a real mispronunciation. Numbers
are not compared: the voice says them as words and the transcriber writes digits.

The transcripts are cached beside the mp3 files, so a second run only recomputes the report. The script changes no
edition, lexicon or state file.

usage:
    uv run python -m weekly_ai_briefing.find_mispronounciations                  # newest edition, all sections
    uv run python -m weekly_ai_briefing.find_mispronounciations 2026-12-05 --section 1 3
"""

import argparse
import difflib
import json
import re
import subprocess
import time
from collections import Counter, defaultdict
from collections.abc import Sequence
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

import imageio_ffmpeg
import numpy as np

from weekly_ai_briefing.config import EDITION_PREFIX, HTML_FOLDER, MP3_FOLDER
from weekly_ai_briefing.pronouncer_lexicon import read_lexicon
from weekly_ai_briefing.speech_check import (
    MAX_EXPECTED_SPAN,
    MAX_HEARD_SPAN,
    SOUND_MATCH,
    WHISPER_RATE,
    heard_tokens,
    load_model,
    sound_match,
    tokens,
)

TRANSCRIPT_FOLDER_NAME = "transcripts"
SOUNDS_LIST_LIMIT = 80
REPORT_NAME = "mispronounciations.md"
COMMON_MIN_COUNT = 10  # a word type seen this often is "common"
SYSTEMATIC_MIN_MISSES = 2
SYSTEMATIC_MIN_RATE = 0.5
NEAR_RATIO = 0.8
ONCE_LIST_LIMIT = 60
SKIPPED_TAGS = {"sup", "table", "audio", "style", "script", "head"}
TEXT_TAGS = {"h2", "h3", "p", "li"}
HEADING_TAGS = {"h2", "h3"}


@dataclass(frozen=True)
class Segment:
    number: int
    title: str
    text: str
    mp3: str


@dataclass(frozen=True)
class Event:
    section: int
    expected: str
    heard: str
    time: float


@dataclass
class Comparison:
    hits: Counter[str] = field(default_factory=Counter)
    misses: Counter[str] = field(default_factory=Counter)
    events: list[Event] = field(default_factory=list)
    unaligned_tokens: int = 0
    extra_heard: int = 0


class SegmentParser(HTMLParser):
    """Collects the spoken text of each section that has an audio player."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.sections: list[Segment] = []
        self.number = 0
        self.mp3: str | None = None
        self.parts: list[str] = []
        self.skipping = 0
        self.element: str | None = None
        self.buffer: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if tag == "section":
            self.finish_section()
            match = re.fullmatch(r"section-(\d+)", values.get("id") or "")
            self.number = int(match[1]) if match else 0
        elif tag == "source" and self.mp3 is None and values.get("src"):
            self.mp3 = (values["src"] or "").rsplit("/", 1)[-1]
        if tag in SKIPPED_TAGS:
            self.skipping += 1
        elif tag in TEXT_TAGS and not self.skipping:
            self.element, self.buffer = tag, []

    def handle_endtag(self, tag: str) -> None:
        if tag in SKIPPED_TAGS:
            self.skipping = max(0, self.skipping - 1)
        elif tag == self.element:
            text = " ".join("".join(self.buffer).split())
            if text:
                self.parts.append(text + ("." if tag in HEADING_TAGS and not text.endswith(".") else ""))
            self.element = None
        elif tag == "section":
            self.finish_section()

    def handle_data(self, data: str) -> None:
        if self.element and not self.skipping:
            self.buffer.append(data)

    def finish_section(self) -> None:
        if self.number and self.mp3 and self.parts:
            title = self.parts[0].removesuffix(".")
            self.sections.append(Segment(self.number, title, "\n\n".join(self.parts), self.mp3))
        self.number, self.mp3, self.parts, self.element = 0, None, [], None


def voiced_segments(html: str) -> list[Segment]:
    """The sections of an edition page that have audio, with the words the voice speaks."""
    parser = SegmentParser()
    parser.feed(html)
    parser.close()
    parser.finish_section()
    return parser.sections


def compare(expected: list[str], heard: list[tuple[str, float]], section: int = 0) -> Comparison:
    """Aligns the expected words with the heard ones; counts each expected word as a hit or a miss."""
    result = Comparison()
    heard_words = [word for word, _ in heard]

    def time_at(index: int) -> float:
        return heard[min(index, len(heard) - 1)][1] if heard else 0.0

    for kind, i1, i2, j1, j2 in difflib.SequenceMatcher(None, expected, heard_words, autojunk=False).get_opcodes():
        if kind == "equal":
            result.hits.update(expected[i1:i2])
        elif kind == "insert":
            result.extra_heard += j2 - j1
        elif i2 - i1 <= MAX_EXPECTED_SPAN and j2 - j1 <= MAX_HEARD_SPAN:
            result.misses.update(expected[i1:i2])
            result.events.append(
                Event(section, " ".join(expected[i1:i2]), " ".join(heard_words[j1:j2]) or "(nothing)", time_at(j1))
            )
        else:
            result.unaligned_tokens += i2 - i1
    return result


def clock(seconds: float) -> str:
    return f"{int(seconds) // 60:02d}:{int(seconds) % 60:02d}"


def rate(misses: int, total: int) -> str:
    return f"{misses / total:.1%} ({misses} of {total})" if total else "n/a"


def summarise(
    titles: dict[int, str],
    comparisons: dict[int, Comparison],
    lexicon_tokens: dict[str, list[str]],
    sounds: dict[tuple[str, str], float],
) -> str:
    """The markdown report."""
    hits: Counter[str] = Counter()
    misses: Counter[str] = Counter()
    for comparison in comparisons.values():
        hits.update(comparison.hits)
        misses.update(comparison.misses)
    events = [event for number in sorted(comparisons) for event in comparisons[number].events]
    variants: dict[str, Counter[str]] = defaultdict(Counter)
    first_seen: dict[str, Event] = {}
    for event in events:
        for word in event.expected.split():
            variants[word][event.heard] += 1
            first_seen.setdefault(word, event)
    total = {word: hits[word] + misses[word] for word in set(hits) | set(misses)}

    lines = [
        "# Mispronunciations",
        "",
        "## Overall",
        "",
        "| Section | Title | Expected words | Hit rate | Unaligned words | Extra heard words |",
        "|---|---|---|---|---|---|",
    ]
    for number, comparison in sorted(comparisons.items()):
        count = sum(comparison.hits.values()) + sum(comparison.misses.values()) + comparison.unaligned_tokens
        hit = sum(comparison.hits.values())
        lines.append(
            f"| {number} | {titles[number]} | {count} | {hit / count:.1%} | {comparison.unaligned_tokens} | "
            f"{comparison.extra_heard} |"
            if count
            else f"| {number} | {titles[number]} | 0 | n/a | 0 | 0 |"
        )
    count = sum(total.values()) + sum(c.unaligned_tokens for c in comparisons.values())
    lines.append(
        f"| all | | {count} | {sum(hits.values()) / count:.1%} | "
        f"{sum(c.unaligned_tokens for c in comparisons.values())} | "
        f"{sum(c.extra_heard for c in comparisons.values())} |"
        if count
        else "| all | | 0 | n/a | 0 | 0 |"
    )

    def group_rate(members: list[str]) -> str:
        return rate(sum(misses[word] for word in members), sum(total[word] for word in members))

    common = [word for word, n in total.items() if n >= COMMON_MIN_COUNT]
    once = [word for word, n in total.items() if n == 1]
    other = [word for word, n in total.items() if 1 < n < COMMON_MIN_COUNT]
    lines += [
        "",
        "## Noise floor",
        "",
        "Miss rate by how often the word type occurs in the run. Common words are spoken clearly, so their rate "
        "is the measure's own error.",
        "",
        f"- Word types seen {COMMON_MIN_COUNT} or more times ({len(common)} types): {group_rate(common)}",
        f"- Word types seen 2 to {COMMON_MIN_COUNT - 1} times ({len(other)} types): {group_rate(other)}",
        f"- Word types seen once ({len(once)} types): {group_rate(once)}",
    ]

    def best_variant_near(word: str) -> bool:
        return any(
            difflib.SequenceMatcher(None, word, variant).ratio() >= NEAR_RATIO
            for variant in variants[word]
            if variant != "(nothing)" and " " not in variant
        )

    systematic = sorted(
        (
            word
            for word in misses
            if misses[word] >= SYSTEMATIC_MIN_MISSES and misses[word] / total[word] >= SYSTEMATIC_MIN_RATE
        ),
        key=lambda word: (-misses[word], word),
    )
    known = {token for name_tokens in lexicon_tokens.values() for token in name_tokens}
    lines += [
        "",
        "## Systematic misses",
        "",
        f"Word types missed at least {SYSTEMATIC_MIN_MISSES} times, in at least {SYSTEMATIC_MIN_RATE:.0%} of "
        "their occurrences. L: the word is part of a name in the pronouncer lexicon. Near: some heard variant is "
        "spelled almost like the word.",
        "",
        "| Word | L | Seen | Missed | Heard as | Near | First |",
        "|---|---|---|---|---|---|---|",
    ]
    for word in systematic:
        heard_as = ", ".join(f"{variant} x{n}" for variant, n in variants[word].most_common(3))
        first = first_seen[word]
        lines.append(
            f"| {word} | {'L' if word in known else ''} | {total[word]} | {misses[word]} | {heard_as} | "
            f"{'yes' if best_variant_near(word) else ''} | section {first.section} {clock(first.time)} |"
        )
    if not systematic:
        lines.append("| (none) | | | | | | |")
    near = sum(best_variant_near(word) for word in systematic)
    different = sorted(
        (event for event in events if sounds[(event.expected, event.heard)] < SOUND_MATCH),
        key=lambda event: (sounds[(event.expected, event.heard)], event.section, event.time),
    )
    different_words = Counter(word for event in different for word in event.expected.split())
    lines += [
        "",
        f"{len(systematic)} systematic word types; {near} of them near, {len(systematic) - near} not.",
        "",
        "## Sounds different",
        "",
        "Mismatches whose heard words do not sound like what the voice was given to say (phoneme similarity below "
        f"{SOUND_MATCH:.0%}). These are the candidates for a real mispronunciation; the rest are spellings.",
        "",
        f"{len(different)} of {len(events)} mismatches, {sum(different_words.values())} of "
        f"{sum(misses.values())} missed words. Miss rate by sound over all words: "
        f"{rate(sum(different_words.values()), sum(total.values()))}.",
        "",
        "| Expected | Heard | Sound match | Where |",
        "|---|---|---|---|",
    ]
    for event in different[:SOUNDS_LIST_LIMIT]:
        lines.append(
            f"| {event.expected} | {event.heard} | {sounds[(event.expected, event.heard)]:.2f} | "
            f"section {event.section} {clock(event.time)} |"
        )
    if len(different) > SOUNDS_LIST_LIMIT:
        lines.append(f"| and {len(different) - SOUNDS_LIST_LIMIT} more | | | |")
    lines += ["", "## Seen once or inconsistent", ""]

    rest = [event for event in events if any(word not in systematic for word in event.expected.split())]
    for event in rest[:ONCE_LIST_LIMIT]:
        lines.append(f"- {event.expected} -> {event.heard} (section {event.section} {clock(event.time)})")
    if len(rest) > ONCE_LIST_LIMIT:
        lines.append(f"- and {len(rest) - ONCE_LIST_LIMIT} more")

    lines += [
        "",
        "## Lexicon check",
        "",
        "Names in the pronouncer lexicon that occur in the run: words that sound as intended (see Sounds different) "
        "out of words spoken.",
        "",
    ]
    rows = []
    for name, name_tokens in lexicon_tokens.items():
        seen = sum(total.get(token, 0) for token in name_tokens)
        if seen:
            rows.append((sum(different_words[token] for token in name_tokens), name, seen))
    for missed, name, seen in sorted(rows, key=lambda row: (-row[0], row[1])):
        lines.append(f"- {name}: {seen - missed}/{seen}")
    if not rows:
        lines.append("- (no lexicon names occur)")
    return "\n".join(lines) + "\n"


def cached_words(mp3: Path, cache: Path) -> list[tuple[str, float]] | None:
    """The stored transcript of mp3, if it was made from this very file."""
    if not cache.is_file():
        return None
    stored = json.loads(cache.read_text(encoding="utf-8"))
    status = mp3.stat()
    if stored["mp3_size"] != status.st_size or stored["mp3_mtime_ns"] != status.st_mtime_ns:
        return None
    return [(word, start) for word, start in stored["words"]]


def decode_audio(mp3: Path) -> np.ndarray:
    """The mp3 as mono float32 samples at Whisper's 16 kHz; faster-whisper 1.2.1's own decoder fails with av 19."""
    command = [
        imageio_ffmpeg.get_ffmpeg_exe(),
        "-loglevel",
        "error",
        "-i",
        str(mp3),
        "-f",
        "f32le",
        "-ac",
        "1",
        "-ar",
        str(WHISPER_RATE),
        "pipe:1",
    ]
    return np.frombuffer(subprocess.run(command, capture_output=True, check=True).stdout, dtype=np.float32)


def transcribe(model: Any, mp3: Path, cache: Path) -> list[tuple[str, float]]:
    """Every word Whisper hears in mp3, with its start second.

    No prompt or hotwords: on this edition, hotwords of the lexicon names made Whisper drop words and invent names
    ("qedrobots"), and tripled the time. Whether the voice said a word right is judged by sound (sound_match), not by
    spelling.
    """
    started = time.monotonic()
    segments, _ = model.transcribe(
        decode_audio(mp3),
        language="en",
        beam_size=1,
        word_timestamps=True,
        condition_on_previous_text=False,
        vad_filter=False,
    )
    words = [(word.word, float(word.start)) for segment in segments for word in segment.words or []]
    status = mp3.stat()
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(
        json.dumps({"mp3_size": status.st_size, "mp3_mtime_ns": status.st_mtime_ns, "words": words}), encoding="utf-8"
    )
    seconds = int(time.monotonic() - started)
    print(f"  transcribed {mp3.name} in {seconds // 60}:{seconds % 60:02d}")
    return words


def newest_date() -> str:
    pages = sorted(HTML_FOLDER.glob("*-ai-outlook-briefing.html"))
    if not pages:
        raise SystemExit(f"error: no edition pages in {HTML_FOLDER}")
    return pages[-1].name[:10]


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="Find words the speech engine says wrongly, by transcribing its audio."
    )
    parser.add_argument("date", nargs="?", help="edition date, YYYY-MM-DD; default the newest page")
    parser.add_argument(
        "--section", type=int, nargs="+", metavar="N", help="1-based sections to check; default all voiced"
    )
    args = parser.parse_args(argv)
    date = args.date or newest_date()
    page = HTML_FOLDER / f"{date}-ai-outlook-briefing.html"
    if not page.is_file():
        raise SystemExit(f"error: {page} not found")
    segments = {segment.number: segment for segment in voiced_segments(page.read_text(encoding="utf-8"))}
    wanted = args.section or sorted(segments)
    for number in wanted:
        if number not in segments:
            raise SystemExit(f"error: no audio for section {number}")
    folder = MP3_FOLDER / f"{EDITION_PREFIX}{date}"
    work: list[tuple[Segment, Path, Path]] = []
    for number in wanted:
        segment = segments[number]
        mp3 = folder / segment.mp3
        if not mp3.is_file():
            raise SystemExit(f"missing mp3: {mp3}")
        work.append((segment, mp3, folder / TRANSCRIPT_FOLDER_NAME / f"{number:02d}.json"))

    model: Any = None
    comparisons: dict[int, Comparison] = {}
    for segment, mp3, cache in work:
        words = cached_words(mp3, cache)
        if words is None:
            model = model or load_model()
            words = transcribe(model, mp3, cache)
        comparisons[segment.number] = compare(tokens(segment.text), heard_tokens(words), segment.number)
    lexicon = read_lexicon()
    lexicon_tokens = {name: tokens(name) for name in lexicon}
    from weekly_ai_briefing.email_briefing.audio import (
        load_kokoro,
    )  # imported late: it loads the speech engine's module

    kokoro = load_kokoro()
    ipa_of = {" ".join(tokens(name)): entry.ipa.replace("g", "ɡ") for name, entry in lexicon.items()}
    sounds = {
        (event.expected, event.heard): sound_match(
            event.expected, event.heard, ipa_of, lambda text: kokoro.tokenizer.phonemize(text, "en-us")
        )
        for comparison in comparisons.values()
        for event in comparison.events
    }
    report = summarise({segment.number: segment.title for segment, _, _ in work}, comparisons, lexicon_tokens, sounds)
    (folder / REPORT_NAME).write_text(report, encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
