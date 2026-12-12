#! python3
# usage: uv run python -m weekly_ai_briefing.email_briefing [--voice [--section N [N ...]] [--no-check]] [--email]
#
# Weekly order: --voice writes the mp3 files; weekly_ai_briefing.publish uploads them and builds the
# pages; push; then --email mails the link to the latest briefing's page (it refuses until the page is live).
# Email credentials come from the environment; see mailer.py.

import argparse
import urllib.error
import urllib.request
from pathlib import Path

from weekly_ai_briefing.bottom_matter import split_bottom_matter
from weekly_ai_briefing.config import MARKDOWN_FOLDER, MP3_FOLDER
from weekly_ai_briefing.html_rendering import render_template
from weekly_ai_briefing.pronouncers import pronunciations
from weekly_ai_briefing.speech_check import SpeechChecker

from .audio import SpokenFlag, generate_mp3, make_checker
from .briefing import (
    Section,
    edition_name,
    edition_page_url,
    find_latest_briefing,
    is_text_only,
    mp3_filename,
    split_sections,
)
from .mailer import send_email

SPEECH_CHECK_REPORT = "speech_check.md"


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Voice the latest weekly briefing and/or email the link to its page.")
    parser.add_argument(
        "--voice",
        action="store_true",
        help="write one mp3 per section to editions/mp3_format/ai-outlook-briefing-<date>/",
    )
    parser.add_argument(
        "--section",
        type=int,
        nargs="+",
        metavar="N",
        default=None,
        help="with --voice: 1-based section numbers to voice (default: all sections)",
    )
    parser.add_argument(
        "--email",
        action="store_true",
        help="email the link to the latest briefing's published page",
    )
    parser.add_argument(
        "--no-check",
        action="store_true",
        help="with --voice: skip the speech check (transcribing each sentence and voicing flagged ones again), "
        "which needs faster-whisper and the local large-v3 model",
    )
    args = parser.parse_args(argv)
    if args.no_check and not args.voice:
        parser.error("--no-check only applies with --voice")
    if not (args.voice or args.email):
        parser.error("nothing to do; pass --voice and/or --email")
    if args.section is not None and not args.voice:
        parser.error("--section only applies with --voice")
    return args


def select_sections(requested: list[int] | None, count: int) -> set[int]:
    """Returns the 1-based section numbers to process, exiting if any is out of range."""
    selected = set(requested) if requested is not None else set(range(1, count + 1))
    invalid = sorted(n for n in selected if not 1 <= n <= count)
    if invalid:
        raise SystemExit(f"error: --section {invalid} out of range; the briefing has sections 1-{count}")
    return selected


def email_subject(date: str) -> str:
    return f"AI Off-Consensus: The Entropy Brief - {date}"


def email_body(date: str, page_url: str, sections: list[Section]) -> str:
    lines = [
        "Hi Steve,",
        "",
        f"This week's AI briefing (dated {date}) is ready to read and listen to:",
        page_url,
        "",
        "Sections:",
        *(
            f"{number}. {section.title}: {page_url}#section-{number}"
            for number, section in enumerate(sections, start=1)
        ),
    ]
    return "\n".join(lines) + "\n"


def email_html(date: str, page_url: str, sections: list[Section]) -> str:
    """The HTML alternative of email_body: the same greeting, page link and section links."""
    return render_template(
        "email_base.html.j2", subject=email_subject(date), date=date, page_url=page_url, sections=sections
    )


def page_is_live(url: str) -> bool:
    request = urllib.request.Request(url, method="HEAD")
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            return response.status == 200
    except urllib.error.URLError:  # includes HTTPError, e.g. 404 before GitHub Pages has built the page
        return False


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
    briefing_stem: str, date: str, sections: list[Section], selected: set[int], checker: SpeechChecker | None = None
) -> None:
    edition_folder = MP3_FOLDER / edition_name(date)
    edition_folder.mkdir(parents=True, exist_ok=True)
    pronounced = pronunciations("\n".join(section.markdown for section in sections))
    flags: dict[int, list[SpokenFlag]] = {}
    for number, section in enumerate(sections, start=1):
        if number not in selected:
            continue
        print(f"[{number}/{len(sections)}] {section.title}")
        if is_text_only(section):
            print("  Text-only section; nothing to generate")
            continue
        flags[number] = generate_mp3(
            section.markdown, edition_folder / mp3_filename(briefing_stem, number), pronounced, checker
        )
    if checker is not None:
        report = edition_folder / SPEECH_CHECK_REPORT
        write_speech_check_report(report, flags)
        print(f"Speech check: {sum(len(found) for found in flags.values())} words still flagged; see {report}")


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    try:
        briefing_path, date = find_latest_briefing(MARKDOWN_FOLDER)
        _, body = split_bottom_matter(briefing_path.read_text(encoding="utf-8"))
        sections = split_sections(body)
        print(f"Using {briefing_path}: {len(sections)} sections")
        if args.voice:
            checker = None if args.no_check else make_checker()
            voice_sections(briefing_path.stem, date, sections, select_sections(args.section, len(sections)), checker)
        if args.email:
            page_url = edition_page_url(briefing_path.stem)
            if not page_is_live(page_url):
                raise SystemExit(
                    f"error: {page_url} is not live; run weekly_ai_briefing.publish, push, "
                    "wait for GitHub Pages to build, then retry"
                )
            send_email(
                subject=email_subject(date),
                body=email_body(date, page_url, sections),
                html_body=email_html(date, page_url, sections),
            )
    except KeyboardInterrupt:
        print("Interrupted")


if __name__ == "__main__":
    main()
