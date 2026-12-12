"""Voices the latest briefing section by section into mp3 files."""

import re
from pathlib import Path

from weekly_ai_briefing.audio.synthesis import SpokenFlag, generate_mp3, make_audio_checker
from weekly_ai_briefing.config import GEMINI_FOLDER, MARKDOWN_FOLDER, MP3_FOLDER
from weekly_ai_briefing.edition.bottom_matter import split_bottom_matter
from weekly_ai_briefing.edition.files import audio_stem, edition_name, latest_briefing, latest_gemini, mp3_filename
from weekly_ai_briefing.edition.sections import Section, is_text_only, split_sections
from weekly_ai_briefing.pronunciation.lexicon import read_lexicon
from weekly_ai_briefing.pronunciation.markup import normalize_ipa, pronunciations

SPEECH_CHECK_REPORT = "speech_check.md"


def select_sections(requested: list[int] | None, count: int) -> set[int]:
    """Returns the 1-based section numbers to process; raises ValueError if any is out of range."""
    selected = set(requested) if requested is not None else set(range(1, count + 1))
    invalid = sorted(n for n in selected if not 1 <= n <= count)
    if invalid:
        raise ValueError(f"--section {invalid} out of range; the briefing has sections 1-{count}")
    return selected


def write_speech_check_report(path: Path, flags: dict[int, list[SpokenFlag]]) -> None:
    """Lists the words that still sounded different from the text after the retakes; none are acted on."""
    lines = [
        "# Speech check",
        "",
        "Words that still sounded different from the text on the best take of their sentence. Most of these "
        "are the transcriber's spelling, not the voice: in a listening test, 4 of 29 such flags were real.",
        "",
    ]
    for number, found in sorted(flags.items()):
        lines += [
            f"- Section {number}: {flag.expected} -> {flag.heard} ({flag.sound:.2f}): {flag.sentence}" for flag in found
        ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def voice_sections(
    *,
    briefing_stem: str,
    edition_folder: Path,
    sections: list[Section],
    selected: set[int],
    check: bool = True,
    lexicon: dict[str, str] | None = None,
) -> None:
    checker = make_audio_checker() if check else None
    edition_folder.mkdir(parents=True, exist_ok=True)
    pronounced = {**(lexicon or {}), **pronunciations("\n".join(section.markdown for section in sections))}
    flags: dict[int, list[SpokenFlag]] = {}
    for number, section in enumerate(sections, start=1):
        if number not in selected:
            continue
        print(f"[{number}/{len(sections)}] {section.title}")
        if is_text_only(section):
            print("  Text-only section; nothing to generate")
            continue
        flags[number] = generate_mp3(
            section.markdown,
            edition_folder / mp3_filename(briefing_stem, number),
            pronounced,
            checker,
        )
    if checker is not None:
        report = edition_folder / SPEECH_CHECK_REPORT
        write_speech_check_report(report, flags)
        print(f"Speech check: {sum(len(found) for found in flags.values())} words still flagged; see {report}")


def voice_latest(requested: list[int] | None, check: bool) -> None:
    """Voices the requested 1-based sections (default all) of the latest briefing into editions/mp3_format/."""
    briefing_path, date = latest_briefing(MARKDOWN_FOLDER)
    _, body = split_bottom_matter(briefing_path.read_text(encoding="utf-8"))
    sections = split_sections(body)
    print(f"Using {briefing_path}: {len(sections)} sections")
    voice_sections(
        briefing_stem=audio_stem(date),
        edition_folder=MP3_FOLDER / edition_name(date),
        sections=sections,
        selected=select_sections(requested, len(sections)),
        check=check,
    )


def gemini_markdown(markdown: str) -> str:
    """A Gemini edition as the voicing reads markdown: escapes removed, headings without bold."""
    text = re.sub(r"\\([\\`*_{}\[\]()#+\-.!|>~&])", r"\1", markdown)
    return re.sub(r"^(#+ )\*\*(.*?)\*\*[ \t]*$", r"\1\2", text, flags=re.MULTILINE)


def voice_gemini(requested: list[int] | None, check: bool) -> None:
    """Voices the requested sections of the latest Gemini edition into editions/mp3_format/<date>-gemini/.

    Only the mp3 files are made: the site, the email and Blogger never see this edition.
    """
    path, date = latest_gemini(GEMINI_FOLDER)
    sections = split_sections(gemini_markdown(path.read_text(encoding="utf-8")))
    print(f"Using {path}: {len(sections)} sections")
    voice_sections(
        briefing_stem=f"{date}-gemini",
        edition_folder=MP3_FOLDER / f"{date}-gemini",
        sections=sections,
        selected=select_sections(requested, len(sections)),
        check=check,
        lexicon={name: normalize_ipa(entry.ipa) for name, entry in read_lexicon().items()},
    )
