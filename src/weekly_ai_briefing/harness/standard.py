"""Checks that the facts that matter most rest on a full read or on an independent second source.

Phase C lists every fact behind a signal, a claim revision, a new claim or a regime change under `## Evidence standard`
of its change log, as `- F-05: signal 1: full document`, `- F-94: signal 2: second source: <outlet, date, URL>` or
`- F-120: signal 3: short: <what is missing>`. A line that says "full document" is compared with the fact's Read field.

Run it as `uv run weekly-ai-briefing check-standard <date>`.
"""

import re

from weekly_ai_briefing.generation.run_metrics import runs_folder
from weekly_ai_briefing.generation.verified_facts import part
from weekly_ai_briefing.harness.drafts import parse_facts, read_clean

SIGNAL = re.compile(r"^(\d)\. (F-\d+)\b", re.MULTILINE)
SIGNALS = 5
STANDARD_LINE = re.compile(r"^- (F-\d+): ([^:\n]+): (full document|second source|short)\b(.*)$", re.MULTILINE)


def standard_problems(change_log: str, reads: dict[str, str]) -> list[str]:
    """What keeps the listed facts from meeting the standard; `reads` are the Read fields by fact id."""
    signals = SIGNAL.findall(part(change_log, "Five signals"))
    lines = STANDARD_LINE.findall(part(change_log, "Evidence standard"))
    problems = [] if len(signals) == SIGNALS else [f"{len(signals)} signals start with a fact id, not {SIGNALS}"]
    listed = {fact for fact, _, _, _ in lines}
    problems += [
        f"signal {number}: {fact} has no Evidence standard line" for number, fact in signals if fact not in listed
    ]
    for fact, use, basis, detail in lines:
        if fact not in reads:
            problems.append(f"{fact} ({use}): not a verified fact")
        elif basis == "short":
            problems.append(f"{fact} ({use}): short{detail}")
        elif basis == "full document" and not reads[fact].startswith("full document"):
            problems.append(f"{fact} ({use}): its Read field says {reads[fact].partition(';')[0]!r}")
        elif basis == "second source" and "http" not in detail:
            problems.append(f"{fact} ({use}): the second source has no URL")
    return problems


def check_standard(date: str) -> list[str]:
    run = runs_folder() / date
    facts = parse_facts(read_clean(run / "verified_facts.md"))
    return standard_problems(
        change_log=read_clean(run / "change_log.md"),
        reads={fact.id: fact.field("Read") for fact in facts},
    )
