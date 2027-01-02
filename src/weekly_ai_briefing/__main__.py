"""The command line: `uv run weekly-ai-briefing <command>` or `uv run python -m weekly_ai_briefing <command>`.

Each command parses its arguments, calls one function of the library, and reports the result. Heavy modules (speech
engine, Whisper, the Claude API client) are imported by the command that needs them, so the other commands start fast.
"""

import argparse
import datetime
import os
import re
import sqlite3
import sys
from collections.abc import Callable, Sequence
from pathlib import Path

from weekly_ai_briefing.config import HISTORY_DB, MARKDOWN_FOLDER, REPO_ROOT, SOURCE_CACHE_KEEP

PHASE_LETTERS = ["A", "B", "C", "D"]  # the phases of generation.phases.PHASES, which is slow to import

Handler = Callable[[argparse.Namespace], int | None]


def iso_date(value: str) -> str:
    return datetime.date.fromisoformat(value).isoformat()


def number_range(value: str) -> range:
    """Fact numbers such as "21-40", "7" or "F-21-F-40", both ends included."""
    found = re.fullmatch(r"(?:(?:F|D[1-7])-)?(\d+)(?:-(?:(?:F|D[1-7])-)?(\d+))?", value)
    if found is None:
        raise argparse.ArgumentTypeError(f"{value!r} is not a range of fact numbers such as 21-40")
    return range(int(found[1]), int(found[2] or found[1]) + 1)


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
    from weekly_ai_briefing.generation.preflight import search_warnings

    problems = find_problems()
    for problem in problems:
        print(f"  - {problem}")
    if not problems:
        for warning in search_warnings():
            print(f"Warning: {warning}")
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
        # Only harness runs record usage through this command, and they use the helpers; `generate` does not.
        record_usage(date=args.date, phase=args.phase, minutes=args.minutes, omp_helpers=True)
    print(f"wrote {write_metrics(args.date)}")


def verified(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.generation.verified_facts import write_verified

    print(f"wrote {write_verified(args.date)}")


def sources(args: argparse.Namespace) -> int:
    from weekly_ai_briefing.generation.source_cache import check as check_sources
    from weekly_ai_briefing.generation.source_cache import prune_and_report

    if args.check:
        problems = check_sources(args.check, fact_sheet=args.file)
        checked = args.file.name if args.file else "the fact sheet"
        print("\n".join(problems) if problems else f"Source cache is consistent with {checked}.")
        return 1 if problems else 0
    prune_and_report(args.keep)
    return 0


def lexicon(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.pronunciation.lexicon import add_editions

    add_editions(args.editions)


def mispronunciations(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.audio.mispronunciations import run

    run(args.date, args.section)


def fetch(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.harness.fetching import fetch as save

    # A session that runs this inside the cache folder would otherwise start a second cache there.
    if Path.cwd().is_relative_to(REPO_ROOT):
        os.chdir(REPO_ROOT)
    print(save(date=args.date, url=args.url, verification=args.verification))


def check_draft(args: argparse.Namespace) -> int:
    from weekly_ai_briefing.harness.drafts import check_files, progress

    if args.progress:
        print("\n".join(progress(args.date)))
        return 0
    reports = check_files(date=args.date, paths=args.files)
    for name, report in reports.items():
        print(f"{name}: {f'{len(report.problems)} problem(s)' if report.problems else 'passed'}")
        for problem in report.problems:
            print(f"  - {problem}")
        for note in report.notes:
            print(f"  note: {note}")
    return 1 if any(report.problems for report in reports.values()) else 0


def merge_drafts(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.harness.merging import fact_index, write_merged

    if args.index:
        print(fact_index(args.date))
        return
    path, merged = write_merged(date=args.date, force=args.force)
    print(f"wrote {path.as_posix()}: {merged.facts} facts, {merged.left_out} left out as duplicates or noise")
    if merged.untested:
        print(f"  no Model check line for: {', '.join(merged.untested)}")
    if merged.unplaced:
        print(
            f"  {len(merged.unplaced)} model-check line(s) about no single item: see research_drafts/unplaced_notes.md",
        )


def previous_edition(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.edition.previous import orientation_and_metadata
    from weekly_ai_briefing.edition.previous import previous_edition as find_previous

    path = find_previous(args.date)
    if path is None:
        print("No earlier edition.")
        return
    print(f"{path.as_posix()}: its Orientation part and metadata block only\n")
    print(orientation_and_metadata(path.read_text(encoding="utf-8")))


def clear_tmp(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.harness.scratch import clear_scratch

    print(f"emptied tmp: {clear_scratch()} item(s)")


def start_update(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.harness.update_start import start_update as start

    print("\n".join(start(date=args.date, force=args.force)))


def check_quotes(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.harness.quotes import check_quotes as compare

    count, findings = compare(date=args.date, path=args.file, numbers=args.facts)
    uncopied = [finding.id for finding in findings if finding.no_copy]
    head = f"{count} facts checked, {len(findings) - len(uncopied)} to look at first"
    print(f"{head}, {len(uncopied)} without a saved copy" if uncopied else head)
    for finding in findings:
        for quote in finding.quotes:
            print(f"{finding.id}: quotation not found: {quote[:100]}")
        if finding.figures:
            print(f"{finding.id}: figures not found: {'; '.join(finding.figures)}")
    if uncopied:
        print(f"no saved copy of the source: {', '.join(uncopied)}")


def merge_verdicts(args: argparse.Namespace) -> int:
    from weekly_ai_briefing.harness.verdicts import progress, write_verification

    if args.progress:
        print("\n".join(progress(args.date)))
        return 0
    path, merged = write_verification(date=args.date, force=args.force)
    if merged.problems:
        print(f"wrote nothing: {len(merged.problems)} problem(s)")
        for problem in merged.problems:
            print(f"  - {problem}")
        return 1
    print(f"wrote {path.as_posix()}: {', '.join(f'{name} {n}' for name, n in sorted(merged.counts.items()))}")
    return 0


def state_pack(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.harness.state_pack import write_pack

    path, words = write_pack(date=args.date, worker=args.worker)
    print(f"wrote {path.as_posix()}: {words:,} words")


def checklist(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.harness.checklist import write_checklist

    path, count = write_checklist(args.date)
    print(f"wrote {path.as_posix()}: {count} entries")


def check_edition_review(args: argparse.Namespace) -> int:
    from weekly_ai_briefing.harness.edition_review import check_review

    statements, differences, problems = check_review(args.date)
    for problem in problems:
        print(f"  - {problem}")
    result = f"{len(problems)} problem(s)" if problems else "passed"
    print(f"{statements} statements compared, {differences} difference(s) found; {result}")
    return 1 if problems else 0


def thin_reads(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.harness.standard import thin_facts

    lines = thin_facts(args.date)
    print("\n".join([*lines, f"{len(lines)} to read in full"]) if lines else "none")


def check_standard(args: argparse.Namespace) -> int:
    from weekly_ai_briefing.harness.standard import check_standard as find_shortfalls

    problems = find_shortfalls(args.date)
    for problem in problems:
        print(f"  - {problem}")
    print(f"{len(problems)} shortfall(s)" if problems else "passed")
    return 1 if problems else 0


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


def search_facts(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.history.evidence import open_index as open_ledger
    from weekly_ai_briefing.history.facts import search as find

    found = find(open_ledger(), query=args.query, outside=args.outside, limit=args.limit)
    for fact in found:
        print(f"{fact.date} {fact.id} [{fact.claims or 'no claim'}] {fact.label}")
        print(f"  {fact.fact[:300]}")
        if fact.note:
            print(f"  verdict: {fact.note[:300]}")
    if not found:
        print("No matches.")


def dossier(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.history import evidence

    legs = evidence.read_legs()
    if args.claim not in legs:
        raise ValueError(f"the ledger does not cover {args.claim}; it covers {', '.join(legs)}")
    print(evidence.dossier(evidence.open_index(), claim=args.claim, legs=legs[args.claim], limit=args.limit), end="")


def check_evidence(args: argparse.Namespace) -> int:
    from weekly_ai_briefing.history import evidence

    entries, left_out, legs = evidence.read_ledger(), evidence.read_left_out(), evidence.read_legs()
    usable = (
        evidence.open_index().execute("SELECT date, id, claims FROM facts WHERE verdict != 'unconfirmed'").fetchall()
    )
    problems = evidence.check(entries=entries, legs=legs, run_facts=[(date, fact) for date, fact, _ in usable])
    problems += evidence.coverage_problems(entries=entries, left_out=left_out, named=usable, legs=legs)
    problems += [f"legs.json has no claim {claim}" for claim in evidence.current_claims() if claim not in legs]
    problems += evidence.removed_lines()
    for problem in problems:
        print(f"  - {problem}")
    result = f"{len(problems)} problem(s)" if problems else "passed"
    print(f"{len(entries)} entries, {len(left_out)} facts left out: {result}")
    return 1 if problems else 0


def sample_evidence(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.history import evidence, second_reading

    units = second_reading.draw(
        name=args.name,
        entries=evidence.read_ledger(),
        left_out=evidence.read_left_out(),
        count=args.count,
    )
    if not units:
        raise ValueError(f"the ledger has nothing for {args.name}; name an edition date or a claim")
    model = evidence.CURRENT_MODEL.read_text(encoding="utf-8")
    print(second_reading.sheet(evidence.open_index(), units=units, model=model, legs=evidence.read_legs()))


def compare_evidence(args: argparse.Namespace) -> None:
    from weekly_ai_briefing.history import evidence, second_reading

    readings = second_reading.read_readings(args.name)
    lines = second_reading.disagreements(readings=readings, entries=evidence.read_ledger())
    for line in lines:
        print(f"  - {line}")
    print(f"{len(readings)} facts read twice, {len(lines)} judged differently")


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
    sub.add_argument("file", nargs="?", type=Path, help="with --check, a research draft instead of the fact sheet")
    sub.add_argument("--keep", type=int, default=SOURCE_CACHE_KEEP, help="date folders to keep, with --prune")

    command("reindex", reindex, f"rebuild the edition search index {HISTORY_DB} from every edition")

    sub = command("search", search, "full-text search of the indexed editions (FTS5 query syntax)")
    sub.add_argument("query", help='words to find; quote phrases, use OR, NEAR(...) or prefix*, e.g. "private credit"')
    sub.add_argument("--dimension", help="only sections whose ## title contains this text")
    sub.add_argument("--since", type=iso_date, metavar="YYYY-MM-DD")
    sub.add_argument("--until", type=iso_date, metavar="YYYY-MM-DD")
    sub.add_argument("--limit", type=int, default=10)
    sub.add_argument("--chronological", action="store_true", help="oldest first instead of best match first")

    sub = command("fetch", fetch, "save a page's or PDF's full text to the source cache")
    sub.add_argument("date", type=iso_date, help="edition date, YYYY-MM-DD")
    sub.add_argument("url")
    sub.add_argument("--verification", action="store_true", help="save it as verification's own live copy")

    sub = command("check-draft", check_draft, "check research drafts, or the merged fact sheet, for gaps and format")
    sub.add_argument("date", type=iso_date, help="edition date, YYYY-MM-DD")
    sub.add_argument("files", nargs="*", type=Path, help="D<n>.md or fact_sheet.md; default all seven drafts")
    sub.add_argument("--progress", action="store_true", help="only say how much each worker has written so far")

    sub = command("merge-drafts", merge_drafts, "merge the seven research drafts into the fact sheet")
    sub.add_argument("date", type=iso_date, help="edition date, YYYY-MM-DD")
    sub.add_argument("--index", action="store_true", help="only list every draft fact in one line, to find duplicates")
    sub.add_argument("--force", action="store_true", help="replace an existing fact sheet")

    sub = command("check-quotes", check_quotes, "list quotations and figures missing from the saved sources")
    sub.add_argument("date", type=iso_date, help="edition date, YYYY-MM-DD")
    sub.add_argument("file", nargs="?", type=Path, help="a research draft; default the fact sheet")
    sub.add_argument("--facts", type=number_range, metavar="N-M", help="only facts with these numbers, such as 21-40")

    sub = command("merge-verdicts", merge_verdicts, "merge the verifiers' drafts into verification.md")
    sub.add_argument("date", type=iso_date, help="edition date, YYYY-MM-DD")
    sub.add_argument("--force", action="store_true", help="replace an existing verification.md")
    sub.add_argument("--progress", action="store_true", help="only say how much each verifier has written so far")

    sub = command(
        "check-standard",
        check_standard,
        "check that the signals' facts were read in full or have a second source",
    )
    sub.add_argument("date", type=iso_date, help="edition date, YYYY-MM-DD")

    sub = command("thin-reads", thin_reads, "list the facts likely to matter that have not been read in full")
    sub.add_argument("date", type=iso_date, help="edition date, YYYY-MM-DD")

    sub = command("state-pack", state_pack, "write a smaller copy of the model and state for research or phase B")
    sub.add_argument("date", type=iso_date, help="edition date, YYYY-MM-DD")
    sub.add_argument("worker", choices=[*"1234567", "B"], help="a research dimension, 1 to 7, or B for phase B")

    sub = command("start-update", start_update, "save the model and state table, then date last week's evidence")
    sub.add_argument("date", type=iso_date, help="edition date, YYYY-MM-DD")
    sub.add_argument("--force", action="store_true", help="start over from the copies, losing a revision")

    sub = command("previous-edition", previous_edition, "print the part of the previous edition that phase D may read")
    sub.add_argument("date", type=iso_date, help="edition date, YYYY-MM-DD")

    command("clear-tmp", clear_tmp, "empty tmp/, the agent sessions' scratch folder")

    sub = command("checklist", checklist, "write the week's list of sources research must open")
    sub.add_argument("date", type=iso_date, help="edition date, YYYY-MM-DD")

    sub = command(
        "check-edition-review",
        check_edition_review,
        "check that every difference from the record is settled",
    )
    sub.add_argument("date", type=iso_date, help="edition date, YYYY-MM-DD")

    sub = command("trend", trend, "week-by-week state table rows or watching list from the index")
    sub.add_argument("name", nargs="?", help="part of a row name (or of a watching bullet, with --watching)")
    sub.add_argument("--watching", action="store_true", help="show watching-list bullets instead of table rows")
    sub.add_argument("--full", action="store_true", help="do not shorten each row's text")

    sub = command("claims", claims, "week-by-week status of model claims, watching items and stories from change logs")
    sub.add_argument("name", nargs="?", help="an id such as M-08 or W-02, or part of a name in any week")
    sub.add_argument("--full", action="store_true", help="do not shorten each week's text")

    sub = command("dossier", dossier, "the evidence for and against one claim, from the ledger, at a readable length")
    sub.add_argument("claim", help="a claim id the ledger covers, such as M-08")
    sub.add_argument("--limit", type=int, default=40, help="how many items to show; default 40")

    sub = command("search-facts", search_facts, "full-text search of every run's verified facts (FTS5 query syntax)")
    sub.add_argument("query", help='words to find, e.g. "agent AND credentials"')
    sub.add_argument("--outside", metavar="CLAIM", help="leave out facts already linked to this claim")
    sub.add_argument("--limit", type=int, default=20)

    command("check-evidence", check_evidence, "check the evidence ledger: its entries, gaps, and that none was changed")

    sub = command(
        "sample-evidence",
        sample_evidence,
        "print a sample of the ledger's facts, judgments hidden, to read again",
    )
    sub.add_argument("name", help="an edition date, or a claim id")
    sub.add_argument("--count", type=int, default=30)

    sub = command("compare-evidence", compare_evidence, "list where a second reading and the ledger differ")
    sub.add_argument("name", help="the edition date or claim id of the second reading")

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
