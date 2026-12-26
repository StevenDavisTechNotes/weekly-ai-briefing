"""The command line: `uv run weekly-ai-briefing <command>` or `uv run python -m weekly_ai_briefing <command>`.

Each command parses its arguments, calls one function of the library, and reports the result. Heavy modules (speech
engine, Whisper, the Claude API client) are imported by the command that needs them, so the other commands start fast.
"""

import argparse
import datetime
import sqlite3
import sys
from collections.abc import Callable, Sequence
from pathlib import Path

from weekly_ai_briefing.config import HISTORY_DB, MARKDOWN_FOLDER, SOURCE_CACHE_KEEP

PHASE_LETTERS = ["A", "B", "C", "D"]  # the phases of generation.phases.PHASES, which is slow to import

Handler = Callable[[argparse.Namespace], int | None]


def iso_date(value: str) -> str:
    return datetime.date.fromisoformat(value).isoformat()


def add_section_option(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--section",
        type=int,
        nargs="+",
        metavar="N",
        help="1-based section numbers to use (default: all)",
    )


def generate(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.generation.phases import run_phases

    run_phases(sorted(set(args.phases)), args.date, parallel_research=not args.single_research)


def preflight(args: argparse.Namespace) -> int:
    from weekly_ai_briefing.generation.preflight import preflight as find_problems

    problems = find_problems()
    for problem in problems:
        print(f"  - {problem}")
    print(f"Preflight failed: {len(problems)} problem(s)." if problems else "Preflight passed.")
    return 1 if problems else 0


def check(args: argparse.Namespace) -> int:
    from weekly_ai_briefing.edition.checks import check_path
    from weekly_ai_briefing.edition.files import latest_briefing

    paths: list[Path] = list(args.paths)
    if args.latest:
        paths.append(latest_briefing(MARKDOWN_FOLDER)[0])
    if not paths:
        raise ValueError("name edition files, or pass --latest")
    failed = False
    for path in paths:
        problems, words = check_path(path)
        print(f"{path}: {'passed' if not problems else f'{len(problems)} problem(s)'}, about {words:,} spoken words")
        for problem in problems:
            print(f"  - {problem}")
        failed = failed or bool(problems)
    return 1 if failed else 0


def voice(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.audio.voicing import voice_latest

    voice_latest(args.section, check=not args.no_check)


def email(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.publishing.mail import send_latest_edition

    send_latest_edition()


def blogger(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.publishing.blogger import convert_edition

    for path in convert_edition(args.source):
        print(f"Wrote {path}")


def site(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.publishing.site import publish_site

    publish_site(args.date, upload=args.upload)


def release(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.publishing.pipeline import run_release

    run_release()


def metrics(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.generation.run_metrics import history, record_usage, write_metrics

    if args.history:
        print(history(), end="")
        return
    if args.date is None:
        raise ValueError("give an edition date, or --history")
    if args.phase:
        if args.minutes is None:
            raise ValueError("--phase needs --minutes")
        record_usage(args.date, args.phase, args.minutes)
    print(f"wrote {write_metrics(args.date)}")


def verified(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.generation.verified_facts import write_verified

    print(f"wrote {write_verified(args.date)}")


def sources(args: argparse.Namespace) -> int:
    from weekly_ai_briefing.generation.source_cache import check as check_sources
    from weekly_ai_briefing.generation.source_cache import prune_and_report

    if args.check:
        problems = check_sources(args.check)
        print("\n".join(problems) if problems else "Source cache is consistent with the fact sheet.")
        return 1 if problems else 0
    prune_and_report(args.keep)
    return 0


def lexicon(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.pronunciation.lexicon import add_editions

    add_editions(args.editions)


def mispronunciations(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.audio.mispronunciations import run

    run(args.date, args.section)


def open_index() -> sqlite3.Connection:
    from weekly_ai_briefing.history.index import connect

    if not HISTORY_DB.exists():
        raise FileNotFoundError(f"{HISTORY_DB} does not exist; build it with: uv run weekly-ai-briefing reindex")
    return connect()


def reindex(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.history.index import reindex as rebuild

    for date, sections in rebuild():
        print(f"{date}: {sections} sections")


def search(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.history.index import search as find

    connection = open_index()
    hits = find(
        connection,
        args.query,
        dimension=args.dimension,
        since=args.since,
        until=args.until,
        limit=args.limit,
        chronological=args.chronological,
    )
    for hit in hits:
        print(f"{hit.date}  {hit.dimension} > {hit.heading or '(opening)'}")
        print(f"  {' '.join(hit.snippet.split())}")
        if urls := hit.sources.split():
            more = f" (+{len(urls) - 3} more)" if len(urls) > 3 else ""
            print(f"  sources: {' '.join(urls[:3])}{more}")
    if not hits:
        print("No matches.")


def trend(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.history import trend as timelines

    connection = open_index()
    if args.watching:
        print(timelines.watching_timeline(connection, args.name), end="")
    elif args.name:
        print(timelines.row_timeline(connection, args.name, full=args.full), end="")
    else:
        print(timelines.state_matrix(connection), end="")


def claims(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.history import trend as timelines

    connection = open_index()
    if args.name:
        print(timelines.claim_timeline(connection, args.name, full=args.full), end="")
    else:
        print(timelines.claim_matrix(connection), end="")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="weekly-ai-briefing", description="Weekly AI briefing pipeline.")
    commands = parser.add_subparsers(dest="command", required=True, metavar="command")

    def command(name: str, handler: Handler, help: str) -> argparse.ArgumentParser:
        subparser = commands.add_parser(name, help=help, description=help)
        subparser.set_defaults(handler=handler)
        return subparser

    sub = command("generate", generate, "run briefing phases through the Claude API")
    sub.add_argument(
        "phases",
        nargs="*",
        choices=PHASE_LETTERS,
        default=PHASE_LETTERS,
        help="phases to run, in order (default: A B C D)",
    )
    sub.add_argument(
        "--date",
        default=datetime.date.today().isoformat(),
        type=iso_date,
        help="edition publication date, YYYY-MM-DD (default: today)",
    )
    sub.add_argument(
        "--single-research",
        action="store_true",
        help="run phase A as one request instead of seven parallel dimension workers and a merging lead",
    )

    command("preflight", preflight, "check that omp will run each phase on its own model and effort")

    sub = command("check", check, "check edition markdown against the phase D writing rules")
    sub.add_argument("paths", nargs="*", type=Path, help="edition markdown files")
    sub.add_argument("--latest", action="store_true", help="check the newest edition in editions/markdown_format")

    sub = command("voice", voice, "write one mp3 per section of the latest briefing to editions/mp3_format/")
    add_section_option(sub)
    sub.add_argument(
        "--no-check",
        action="store_true",
        help="skip the speech check (transcribing each sentence and voicing flagged ones again), "
        "which needs faster-whisper and the local large-v3 model",
    )

    command("email", email, "email the link to the latest briefing's published page")

    sub = command("blogger", blogger, "convert a briefing to a Blogger import file")
    sub.add_argument(
        "source",
        type=Path,
        nargs="?",
        help="path to a .md file in editions/markdown_format (default: the latest briefing)",
    )

    sub = command("site", site, "upload an edition's audio to a GitHub release and rebuild the Pages site")
    sub.add_argument("--date", metavar="YYYY-MM-DD", help="edition to upload (default: the latest)")
    sub.add_argument(
        "--upload",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="upload the edition's mp3 files to its release; --no-upload only rebuilds the site",
    )

    command("release", release, "check, voice, publish, push and email the newest edition")

    sub = command("metrics", metrics, "write or show briefing run metrics")
    sub.add_argument("date", nargs="?", help="edition date, YYYY-MM-DD")
    sub.add_argument("--phase", choices=PHASE_LETTERS, help="record usage for this phase instead")
    sub.add_argument("--minutes", type=float)
    sub.add_argument("--history", action="store_true", help="print one line per run")

    sub = command("verified", verified, "build verified_facts.md from the fact sheet and verification")
    sub.add_argument("date", help="edition date, YYYY-MM-DD")

    sub = command("sources", sources, "manage the short-lived cache of sources phase A read")
    what = sub.add_mutually_exclusive_group(required=True)
    what.add_argument(
        "--prune",
        action="store_true",
        help=f"delete all but the newest {SOURCE_CACHE_KEEP} date folders",
    )
    what.add_argument("--check", metavar="DATE", help="compare the date's fact sheet Read fields with its cache folder")
    sub.add_argument("--keep", type=int, default=SOURCE_CACHE_KEEP, help="date folders to keep, with --prune")

    command("reindex", reindex, f"rebuild the edition search index {HISTORY_DB} from every edition")

    sub = command("search", search, "full-text search of the indexed editions (FTS5 query syntax)")
    sub.add_argument("query", help='words to find; quote phrases, use OR, NEAR(...) or prefix*, e.g. "private credit"')
    sub.add_argument("--dimension", help="only sections whose ## title contains this text")
    sub.add_argument("--since", type=iso_date, metavar="YYYY-MM-DD")
    sub.add_argument("--until", type=iso_date, metavar="YYYY-MM-DD")
    sub.add_argument("--limit", type=int, default=10)
    sub.add_argument("--chronological", action="store_true", help="oldest first instead of best match first")

    sub = command("trend", trend, "week-by-week state table rows or watching list from the index")
    sub.add_argument("name", nargs="?", help="part of a row name (or of a watching bullet, with --watching)")
    sub.add_argument("--watching", action="store_true", help="show watching-list bullets instead of table rows")
    sub.add_argument("--full", action="store_true", help="do not shorten each row's text")

    sub = command("claims", claims, "week-by-week status of model claims, watching items and stories from change logs")
    sub.add_argument("name", nargs="?", help="an id such as M-08 or W-02, or part of a name in any week")
    sub.add_argument("--full", action="store_true", help="do not shorten each week's text")

    sub = command("lexicon", lexicon, "add the names an edition introduced to the pronouncer lexicon")
    sub.add_argument("editions", nargs="+", type=Path, help="edition markdown files, oldest first")

    sub = command("mispronunciations", mispronunciations, "find words the speech engine says wrongly")
    sub.add_argument("date", nargs="?", help="edition date, YYYY-MM-DD; default the newest edition")
    add_section_option(sub)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.handler(args) or 0
    except KeyboardInterrupt:
        print("Interrupted")
        return 130
    except (ValueError, FileNotFoundError, RuntimeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
