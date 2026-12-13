"""Voices the latest briefing section by section into mp3 files."""

from pathlib import Path

from weekly_ai_briefing.audio.speech_text import likely_abbreviations
from weekly_ai_briefing.audio.synthesis import SpokenFlag, generate_mp3, make_audio_checker
from weekly_ai_briefing.config import MARKDOWN_FOLDER, MP3_FOLDER
from weekly_ai_briefing.edition.bottom_matter import split_bottom_matter
from weekly_ai_briefing.edition.files import audio_stem, edition_name, latest_briefing, mp3_filename
from weekly_ai_briefing.edition.sections import Section, is_text_only, split_sections
from weekly_ai_briefing.pronunciation.markup import pronunciations

SPEECH_CHECK_REPORT = "speech_check.md"
LIKELY_ACRONYMS_REPORT = "likely_acronyms.md"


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


def write_likely_acronyms_report(path: Path, found: dict[int, dict[str, str]]) -> None:
    """Lists the abbreviations with periods that the voicing has no rule or pronouncer for, for review."""
    lines = [
        "# Likely abbreviations",
        "",
        "Words with periods that no pronouncer or abbreviation rule covers, so the voice stops at the period and says "
        "them as the engine guesses. Add a pronouncer or an abbreviation rule for any it gets wrong.",
        "",
    ]
    for number, items in sorted(found.items()):
        lines += [f"- Section {number}: {token}: {sentence}" for token, sentence in items.items()]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def voice_sections(
    *,
    briefing_stem: str,
    edition_folder: Path,
    sections: list[Section],
    selected: set[int],
    check: bool = True,
) -> None:
    checker = make_audio_checker() if check else None
    edition_folder.mkdir(parents=True, exist_ok=True)
    pronounced = pronunciations("\n".join(section.markdown for section in sections))
    flags: dict[int, list[SpokenFlag]] = {}
    unknown: dict[int, dict[str, str]] = {}
    for number, section in enumerate(sections, start=1):
        if number not in selected:
            continue
        print(f"[{number}/{len(sections)}] {section.title}")
        if is_text_only(section):
            print("  Text-only section; nothing to generate")
            continue
        unknown[number] = likely_abbreviations(section.markdown, pronounced)
        flags[number] = generate_mp3(
            section.markdown,
            edition_folder / mp3_filename(briefing_stem, number),
            pronounced,
            checker,
        )
    acronyms = edition_folder / LIKELY_ACRONYMS_REPORT
    write_likely_acronyms_report(acronyms, unknown)
    print(f"Likely acronyms: {sum(len(found) for found in unknown.values())} to review; see {acronyms}")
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
