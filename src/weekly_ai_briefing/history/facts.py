"""A full-text index of the verified facts of every run, so that a fact can be found again months later.

Most facts are linked to a claim when they are recorded. A fact that named no claim, or that bears on a claim added
later, can only be found by searching. The index is derived from state/runs/ and refreshed whenever it is opened.
"""

import re
import sqlite3
from pathlib import Path
from typing import NamedTuple

from weekly_ai_briefing.generation.verified_facts import VERDICT_LINE, field_spans, part

HEADING = re.compile(r"^### (F-\d+) (?:\[([^\]]+)\] )?(.*)$", re.MULTILINE)
VERDICT_NOTE = re.compile(r"^- (F-\d+): (.*)$", re.MULTILINE)
CLAIM_ID = re.compile(r"\bM-\d+\b")
# A quoted phrase, or a bare word with a mark inside it, such as post-quantum or GPT-5.6, which FTS5 reads as syntax.
PHRASE_OR_MARKED_WORD = re.compile(r'"[^"]*"|[^\s"()*:,^+]*\w[^\w\s"()*:,^+]+\w[^\s"()*:,^+]*')
URL = re.compile(r"https?://[^\s)>;,\]]+")

SCHEMA = """
CREATE VIRTUAL TABLE IF NOT EXISTS facts USING fts5(
    date UNINDEXED, id UNINDEXED, dimension UNINDEXED, label, fact, detail, claims UNINDEXED, verdict UNINDEXED,
    note UNINDEXED, source UNINDEXED,
    tokenize = 'porter unicode61'
)
"""


class RunFact(NamedTuple):
    date: str
    id: str  # F-01; unique within its date
    dimension: str
    label: str
    fact: str
    detail: str  # figures and the fields that interpret the fact
    claims: str  # the claim ids of its "Bears on" field, separated by spaces
    verdict: str
    note: str  # the verdict line, for runs whose corrections were never applied to the fact's text
    source: str


def parse_facts(date: str, sheet: str, verification: str, corrected: bool) -> list[RunFact]:
    """The facts that verification did not drop. `corrected` says that the sheet has the corrections applied."""
    verdict_part = part(verification, "Verdicts")
    verdicts = {match["id"]: match["verdict"] for match in VERDICT_LINE.finditer(verdict_part)}
    notes = dict(VERDICT_NOTE.findall(verdict_part))
    pieces = HEADING.split(part(sheet, "Facts"))
    found = []
    for name, dimension, label, body in zip(pieces[1::4], pieces[2::4], pieces[3::4], pieces[4::4], strict=True):
        fields = {field: " ".join(body[start:end].partition(":")[2].split()) for field, start, end in field_spans(body)}
        verdict = verdicts.get(name, "unverified")
        if verdict == "dropped":
            continue
        source = URL.search(fields.get("Source", ""))
        found.append(
            RunFact(
                date=date,
                id=name,
                dimension=dimension or "",
                label=label.strip(),
                fact=fields.get("Fact", ""),
                detail=" ".join(fields.get(field, "") for field in ("Figures", "Expected vs. happened", "Consequence")),
                claims=" ".join(sorted(set(CLAIM_ID.findall(fields.get("Bears on", ""))))),
                verdict=verdict,
                note="" if corrected or verdict == "confirmed" else notes.get(name, ""),
                source=source[0].rstrip(".") if source else "",
            ),
        )
    return found


def read_run(run: Path) -> list[RunFact]:
    """One run's facts, from verified_facts.md, or for older runs from the fact sheet and its verdicts."""
    verified, sheet, verification = (run / f"{name}.md" for name in ("verified_facts", "fact_sheet", "verification"))
    source = verified if verified.is_file() else sheet
    if not source.is_file() or not verification.is_file():
        return []
    return parse_facts(
        date=run.name,
        sheet=source.read_text(encoding="utf-8"),
        verification=verification.read_text(encoding="utf-8"),
        corrected=source == verified,
    )


def refresh(connection: sqlite3.Connection, runs: Path) -> int:
    """Rebuilds the table from every run, inside the caller's transaction; returns the number of facts."""
    facts = [fact for run in sorted(runs.iterdir()) if run.is_dir() for fact in read_run(run)] if runs.is_dir() else []
    connection.execute(SCHEMA)
    connection.execute("DELETE FROM facts")
    connection.executemany(f"INSERT INTO facts VALUES ({', '.join('?' * len(RunFact._fields))})", facts)
    return len(facts)


def quoted_words(query: str) -> str:
    """The FTS5 query with each such word in quotation marks."""
    return PHRASE_OR_MARKED_WORD.sub(
        lambda match: match[0] if match[0].startswith('"') else f'"{match[0]}"',
        query,
    )


def search(connection: sqlite3.Connection, query: str, outside: str | None = None, limit: int = 20) -> list[RunFact]:
    """Best match first. `outside` leaves out the facts that already name that claim or are in its ledger."""
    sql = "SELECT * FROM facts WHERE facts MATCH ?"
    values: list[str | int] = [quoted_words(query)]
    if outside:
        sql += (
            " AND (' ' || claims || ' ') NOT LIKE ? AND NOT EXISTS"
            " (SELECT 1 FROM evidence e WHERE e.claim = ? AND e.seen = facts.date AND e.item = facts.id)"
        )
        values += [f"% {outside} %", outside]
    try:
        rows = connection.execute(f"{sql} ORDER BY rank LIMIT ?", [*values, limit]).fetchall()
    except sqlite3.OperationalError as error:
        raise ValueError(f"cannot search for {query!r}: {error}") from error
    return [RunFact(*row) for row in rows]
