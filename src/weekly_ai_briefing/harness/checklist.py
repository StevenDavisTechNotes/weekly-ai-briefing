"""The week's research checklist: every source research must open, each assigned to one dimension's worker.

It joins the standing sources in prompts/A_research/standing_sources.md with what the model and the state table name:
each claim's "check each week" line, each row's measure, and the test-calendar entries due within four weeks. Each
worker reports every entry of its dimension in the `## Checklist` part of its draft, and `check-draft` finds the ones
left out.

Run it as `uv run weekly-ai-briefing checklist <date>`, before the workers start.
"""

import datetime
import re
from dataclasses import dataclass
from pathlib import Path

from weekly_ai_briefing.config import PROMPT_FOLDER
from weekly_ai_briefing.edition.checks import DIMENSIONS
from weekly_ai_briefing.generation.run_metrics import DIMENSION_TAGS, runs_folder
from weekly_ai_briefing.generation.verified_facts import blocks, part

STANDING_SOURCES = PROMPT_FOLDER / "A_research" / "standing_sources.md"
CALENDAR_DAYS = 28
ANY_WORKER = "Any dimension"
ENTRY = re.compile(r"^- (C-\d+): (.+)$", re.MULTILINE)
RESULT = re.compile(r"^- (C-\d+): (read|nothing new|could not be opened)\b:?[ \t]*(.*)$", re.MULTILINE)
CALENDAR_ROW = re.compile(r"^\| (\d{4}-\d{2}-\d{2}) \| ([MW]-\d+) ([^|]*)\| ([^|]*)\|", re.MULTILINE)
TEST_ENTRY = re.compile(r"M-\d+: |Due ")  # an entry that reads a claim's test or a calendar date
SAYS_NOTHING_CHANGED = re.compile(r"nothing new|unchanged", re.IGNORECASE)
QUOTATION = re.compile(r'["\u201c][^"\u201c\u201d]{8,}["\u201d]')
SEPARATOR = re.compile(r";\s+(?![^()]*\))")  # not inside parentheses


@dataclass(frozen=True)
class Source:
    dimension: str  # a dimension's title, or ANY_WORKER
    text: str


def checklist_path(date: str) -> Path:
    return runs_folder() / date / "checklist.md"


def main_dimension(claim_body: str) -> str:
    """The first dimension the claim names, whose worker opens the claim's sources."""
    named = re.search(r"^- Dimensions: (.*)$", claim_body, re.MULTILINE)
    text = re.sub(r"\([^)]*\)", "", named[1]) if named else ""
    found = [(text.index(tag), title) for tag, title in zip(DIMENSION_TAGS, DIMENSIONS, strict=True) if tag in text]
    return min(found)[1] if found else ANY_WORKER


def sources(date: str, standing: str, model: str, table: str) -> list[Source]:
    """Everything to open this week, in the order of the dimensions."""
    found = [
        Source(dimension=title, text=line.removeprefix("- "))
        for title in DIMENSIONS
        for line in part(standing, title).splitlines()
        if line.startswith("- ")
    ]
    homes = {}
    for heading, body in blocks(part(model, "Claims")).items():
        claim = heading.split(" ", 1)[0]
        homes[claim] = main_dimension(body)
        line = re.search(r"^- Check each week: (.*)$", body, re.MULTILINE)
        pieces = SEPARATOR.split(line[1].rstrip(".")) if line else []
        found += [Source(dimension=homes[claim], text=f"{claim}: {piece.removeprefix('and ')}") for piece in pieces]
    for row, body in blocks(part(table, "Row definitions")).items():
        measure = re.search(r"^- Measure: (.*)$", body, re.MULTILINE)
        why = re.search(r"^- Why it is in the table: .*?(M-\d+)", body, re.MULTILINE)
        if measure:
            home = homes.get(why[1], ANY_WORKER) if why else ANY_WORKER
            found.append(Source(dimension=home, text=f"Row {row}: {measure[1]}"))
    last = datetime.date.fromisoformat(date) + datetime.timedelta(days=CALENDAR_DAYS)
    for due, item, name, settles in CALENDAR_ROW.findall(part(model, "Test calendar")):
        if datetime.date.fromisoformat(due) <= last:
            text = f"Due {due}, {item} {name.strip()}: {settles.strip()}"
            found.append(Source(dimension=homes.get(item, ANY_WORKER), text=text))
    order = [*DIMENSIONS, ANY_WORKER]
    return sorted(found, key=lambda source: order.index(source.dimension))


def format_checklist(date: str, found: list[Source]) -> str:
    lines = [f"# Research checklist\n\nEdition: {date}. How to report each entry: `prompts/A_research/prompt.md`."]
    number = 0
    for title in dict.fromkeys(source.dimension for source in found):
        lines.append(f"\n## {title}\n")
        for source in found:
            if source.dimension == title:
                number += 1
                lines.append(f"- C-{number:02d}: {source.text}")
    return "\n".join(lines) + "\n"


def write_checklist(date: str) -> tuple[Path, int]:
    folder = runs_folder().parent
    found = sources(
        date=date,
        standing=STANDING_SOURCES.read_text(encoding="utf-8"),
        model=(folder / "current_model.md").read_text(encoding="utf-8"),
        table=(folder / "state_table.md").read_text(encoding="utf-8"),
    )
    path = checklist_path(date)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(format_checklist(date=date, found=found), encoding="utf-8")
    return path, len(found)


def entries(date: str, title: str) -> dict[str, str]:
    """The checklist's entries under one title; none when the run has no checklist."""
    path = checklist_path(date)
    return dict(ENTRY.findall(part(path.read_text(encoding="utf-8"), title))) if path.is_file() else {}


def result_problems(draft: str, expected: dict[str, str]) -> list[str]:
    """Entries a draft does not account for, and results that say too little."""
    results = {name: (status, detail) for name, status, detail in RESULT.findall(part(draft, "Checklist"))}
    problems = []
    if missing := [name for name in expected if name not in results]:
        problems.append(f"Checklist has no result for: {', '.join(missing)}")
    if empty := [name for name, (_, detail) in results.items() if not detail.strip()]:
        problems.append(f"Checklist results without the facts, latest item or attempts: {', '.join(empty)}")
    unquoted = [
        name
        for name, (status, detail) in results.items()
        if TEST_ENTRY.match(expected.get(name, ""))
        and status != "could not be opened"
        and (status == "nothing new" or SAYS_NOTHING_CHANGED.search(detail))
        and not QUOTATION.search(detail)
    ]
    if unquoted:
        problems.append(
            "Checklist results on a claim's test that say nothing changed without quoting the source: "
            + ", ".join(unquoted),
        )
    return problems


def unopened(draft: str, date: str) -> list[str]:
    """A line for the research limits for each source the draft could not open."""
    path = checklist_path(date)
    names = dict(ENTRY.findall(path.read_text(encoding="utf-8"))) if path.is_file() else {}
    return [
        f"- Checklist source not opened: {names.get(name, name)} Tried: {detail.strip()}"
        for name, status, detail in RESULT.findall(part(draft, "Checklist"))
        if status == "could not be opened"
    ]
