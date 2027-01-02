"""Merges the seven research drafts into the first version of the fact sheet: the lead's step 1 in phase A.

The lead finds the duplicates, with `--index` listing every fact in one line, and writes them to
research_drafts/duplicates.json as {"<draft id>": "<id kept instead>"}, or null for a fact dropped as noise. The merge
then leaves those out, renumbers the rest, and updates every reference to a draft id. Each claim, row and watching item
gets one Model check line joining what the drafts said. The readings are for phase B, which writes the final lines from
the verified facts, not for the lead to condense; model-check lines about no single item go to
research_drafts/unplaced_notes.md.

Run it as `uv run weekly-ai-briefing merge-drafts <date> [--index] [--force]`.
"""

import datetime
import json
import re
from dataclasses import dataclass
from pathlib import Path

from weekly_ai_briefing.edition.checks import DIMENSIONS
from weekly_ai_briefing.generation.run_metrics import SOURCE_URL
from weekly_ai_briefing.generation.verified_facts import part, tracked_items
from weekly_ai_briefing.harness.checklist import unopened
from weekly_ai_briefing.harness.drafts import (
    DraftFact,
    drafts_folder,
    model_lines,
    parse_facts,
    read_clean,
    sheet_path,
    state_texts,
)

DRAFT_ID = re.compile(r"\bD[1-7]-\d+\b")
DROPPED = "a dropped draft fact"


@dataclass(frozen=True)
class Merged:
    text: str
    facts: int
    left_out: int
    untested: list[str]
    unplaced: list[str]


def read_drafts(date: str) -> dict[str, str]:
    """The seven drafts by name; all must exist."""
    paths = [drafts_folder(date) / f"D{number}.md" for number in range(1, len(DIMENSIONS) + 1)]
    if missing := [path.name for path in paths if not path.is_file()]:
        raise FileNotFoundError(f"{drafts_folder(date)} lacks {', '.join(missing)}")
    return {path.stem: read_clean(path) for path in paths}


def index_line(fact: DraftFact) -> str:
    site = SOURCE_URL.search(fact.field("Source"))
    return f"{fact.heading} | {site[1] if site else 'no URL'}"


def fact_index(date: str) -> str:
    """One line for each draft fact: its heading and its source's site."""
    return "\n".join(index_line(fact) for text in read_drafts(date).values() for fact in parse_facts(text))


def read_duplicates(date: str) -> dict[str, str | None]:
    path = drafts_folder(date) / "duplicates.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}


def new_ids(ids: list[str], duplicates: dict[str, str | None]) -> dict[str, str]:
    """The fact-sheet id each draft id becomes; a duplicate takes the id of the fact kept instead."""
    if repeated := sorted({name for name in ids if ids.count(name) > 1}):
        raise ValueError(f"draft ids used twice: {', '.join(repeated)}")
    named = {*duplicates, *(kept for kept in duplicates.values() if kept)}
    if unknown := sorted(named - set(ids)):
        raise ValueError(f"duplicates.json names ids no draft has: {', '.join(unknown)}")
    kept_ids = [name for name in ids if name not in duplicates]
    numbered = {name: f"F-{number:02d}" for number, name in enumerate(kept_ids, 1)}
    for name in duplicates:
        target: str | None = name
        visited: set[str] = set()
        while target in duplicates:
            if target in visited:
                raise ValueError(f"duplicates.json goes in a circle at {target}")
            visited.add(target)
            target = duplicates[target]
        numbered[name] = numbered[target] if target else DROPPED
    return numbered


def merge(date: str, drafts: dict[str, str], duplicates: dict[str, str | None], items: list[str]) -> Merged:
    facts = [fact for text in drafts.values() for fact in parse_facts(text)]
    ids = new_ids(ids=[fact.id for fact in facts], duplicates=duplicates)

    def renumbered(text: str) -> str:
        return DRAFT_ID.sub(lambda match: ids.get(match[0], match[0]), text)

    kept = [fact for fact in facts if fact.id not in duplicates]
    fact_blocks = [f"### {renumbered(fact.heading)}\n\n{renumbered(fact.body)}" for fact in kept]
    said: dict[str, list[str]] = {item: [] for item in items}
    unplaced: list[str] = []
    for name, text in drafts.items():
        for line, subjects in model_lines(text, items):
            note = f"[{name}] {renumbered(line.removeprefix('- '))}"
            for subject in subjects:
                said[subject].append(note)
            if not subjects:
                unplaced.append(note)
    checks = [f"- {item}: {' || '.join(notes)}" for item, notes in said.items() if notes]
    limits = [renumbered(part(text, "Research limits")).strip() for text in drafts.values()]
    limits += [line for text in drafts.values() for line in unopened(draft=text, date=date)]
    day = datetime.date.fromisoformat(date)
    window = f"{day - datetime.timedelta(days=7)} to {day - datetime.timedelta(days=1)}"
    sections = [
        f"# Fact sheet\n\nEdition: {date}. Window: {window}.\n",
        "## Facts\n",
        *fact_blocks,
        "## Model check\n",
        "\n".join(checks) + "\n",
        "## Linked chains\n",
        "## Coverage check\n",
        "## Research limits\n",
        "\n".join(limit for limit in limits if limit) + "\n",
    ]
    return Merged(
        text="\n".join(sections),
        facts=len(kept),
        left_out=len(facts) - len(kept),
        untested=[item for item, notes in said.items() if not notes],
        unplaced=unplaced,
    )


def write_merged(date: str, force: bool = False) -> tuple[Path, Merged]:
    """Writes the fact sheet. An existing one is replaced only with `force`, since the lead edits it afterwards."""
    path = sheet_path(date)
    if path.is_file() and not force:
        raise ValueError(f"{path} exists; --force replaces it and loses any later edits")
    merged = merge(
        date=date,
        drafts=read_drafts(date),
        duplicates=read_duplicates(date),
        items=tracked_items(*state_texts(date)),
    )
    path.write_text(merged.text, encoding="utf-8")
    notes = drafts_folder(date) / "unplaced_notes.md"
    if merged.unplaced:
        notes.write_text("".join(f"- {note}\n" for note in merged.unplaced), encoding="utf-8")
    else:
        notes.unlink(missing_ok=True)
    return path, merged
