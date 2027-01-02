"""Checks that the facts that matter most rest on a full read or on an independent second source.

Phase C lists every fact behind a signal, a claim revision, a new claim or a regime change under `## Evidence standard`
of its change log, as `- F-05: signal 1: full document`, `- F-94: signal 2: second source: <outlet, date, URL>` or
`- F-120: signal 3: short: <what is missing>`. A line that says "full document" is compared with the fact's Read field.
A cited fact that a change does not rest on is listed as `- F-43: M-05 revision: context: <why>`.

For what a law, rule or filing says, "full document" means its text: a summary of it read in full does not count. A fact
whose heading names one and whose source type is not primary therefore needs a second source.

Every fact cited for a revised or new claim under `## Model changes` needs a line, and no more than two claims may be
revised in one edition unless a claim's own test was met.

`thin-reads` runs before phase C: it lists the facts likely to matter that nobody has read in full.

Run them as `uv run weekly-ai-briefing check-standard <date>` and `uv run weekly-ai-briefing thin-reads <date>`.
"""

import re

from weekly_ai_briefing.generation.run_metrics import runs_folder
from weekly_ai_briefing.generation.verified_facts import part
from weekly_ai_briefing.harness.drafts import parse_facts, read_clean
from weekly_ai_briefing.harness.verdicts import VERDICT

SIGNAL = re.compile(r"^(\d)\. (F-\d+)\b", re.MULTILINE)
SIGNALS = 5
STANDARD_LINE = re.compile(r"^- (F-\d+): ([^:\n]+): (full document|second source|short|context)\b(.*)$", re.MULTILINE)
CHANGE_BULLET = re.compile(r"(?P<new>New claim )?(?P<claim>M-\d+) [^:\n]*: (?P<revised>revised\b(?P<met>, test met)?)?")
CITED_FACT = re.compile(r"(?<![/\w])F-\d+")  # not another edition's, such as 2026-12-19/F-06
REVISIONS_A_WEEK = 2
LEGAL_TEXT = re.compile(r"\b(?:[Ll]aws?|[Bb]ills?|Acts?|[Ss]tatutes?|[Rr]egulations?|[Rr]ules?|[Ff]ilings?)\b")


def change_problems(change_log: str, listed: set[str], carrying: set[str]) -> list[str]:
    """What is wrong with the revised and new claims: unlisted or missing facts, and too many revisions."""
    problems = []
    revised = []
    for bullet in re.split(r"^- ", part(change_log, "Model changes"), flags=re.MULTILINE):
        found = CHANGE_BULLET.match(bullet)
        if found is None or not (found["new"] or found["revised"]):
            continue
        claim = found["claim"]
        if not found["new"] and not found["met"]:
            revised.append(claim)
        cited = list(dict.fromkeys(CITED_FACT.findall(bullet)))
        if unlisted := [fact for fact in cited if fact not in listed]:
            problems.append(f"{claim}: cited but not under Evidence standard: {', '.join(unlisted)}")
        if not carrying.intersection(cited):
            problems.append(f"{claim}: no fact under Evidence standard carries the change")
    if len(revised) > REVISIONS_A_WEEK:
        problems.append(
            f'{len(revised)} claims revised without "test met", over the limit of {REVISIONS_A_WEEK}: '
            f"{', '.join(revised)}; list the others as proposed",
        )
    return problems


def standard_problems(change_log: str, reads: dict[str, str], retold: frozenset[str] = frozenset()) -> list[str]:
    """What keeps the listed facts from meeting the standard.

    `reads` are the Read fields by fact id; `retold` are facts about a law, rule or filing not sourced from its text.
    """
    signals = SIGNAL.findall(part(change_log, "Five signals"))
    lines = STANDARD_LINE.findall(part(change_log, "Evidence standard"))
    problems = [] if len(signals) == SIGNALS else [f"{len(signals)} signals start with a fact id, not {SIGNALS}"]
    listed = {fact for fact, _, _, _ in lines}
    carrying = {fact for fact, _, basis, _ in lines if basis != "context"}
    problems += [
        f"signal {number}: {fact} has no Evidence standard line" for number, fact in signals if fact not in carrying
    ]
    problems += change_problems(change_log=change_log, listed=listed, carrying=carrying)
    for fact, use, basis, detail in lines:
        if fact not in reads:
            problems.append(f"{fact} ({use}): not a verified fact")
        elif basis == "context":
            if not detail.strip(": "):
                problems.append(f"{fact} ({use}): context needs a reason")
        elif basis == "short":
            problems.append(f"{fact} ({use}): short{detail}")
        elif basis == "full document" and not reads[fact].startswith("full document"):
            problems.append(f"{fact} ({use}): its Read field says {reads[fact].partition(';')[0]!r}")
        elif basis == "full document" and fact in retold:
            problems.append(
                f"{fact} ({use}): it is about a law, rule or filing and its source type is not primary: read the text, "
                "give a second source or list it as short",
            )
        elif basis == "second source" and "http" not in detail:
            problems.append(f"{fact} ({use}): the second source has no URL")
    return problems


def check_standard(date: str) -> list[str]:
    run = runs_folder() / date
    facts = parse_facts(read_clean(run / "verified_facts.md"))
    return standard_problems(
        change_log=read_clean(run / "change_log.md"),
        reads={fact.id: fact.field("Read") for fact in facts},
        retold=frozenset(
            fact.id
            for fact in facts
            if LEGAL_TEXT.search(fact.heading) and not fact.field("Source type").startswith("primary")
        ),
    )


def thin_facts(date: str) -> list[str]:
    """The facts likely to matter that have neither a full read nor a second source, one line each.

    Likely to matter: a change label other than level only, or a reading of a claim's test.
    """
    run = runs_folder() / date
    verdicts = {}
    if (verification := run / "verification.md").is_file():
        verdicts = dict(VERDICT.findall(part(read_clean(verification), "Verdicts")))
    searched = run / "second_sources.md"
    settled = set(re.findall(r"^- (F-\d+):", read_clean(searched), re.MULTILINE)) if searched.is_file() else set()
    lines = []
    for fact in parse_facts(read_clean(run / "verified_facts.md")):
        if fact.field("Read").startswith("full document") or fact.id in settled:
            continue
        if "second source:" in verdicts.get(fact.id, "").lower():
            continue
        reasons = []
        if (change := fact.field("Change type")) and not change.startswith("level only"):
            reasons.append(change.partition(":")[0])
        if re.search(r"\btest\b", fact.field("Bears on")):
            reasons.append("reads a claim's test")
        if reasons:
            status = fact.field("Read").partition(";")[0]
            lines.append(f"{fact.heading}: {status}; {', '.join(reasons)}")
    return lines
