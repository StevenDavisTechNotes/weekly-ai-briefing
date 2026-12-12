"""A searchable index of every published edition, kept in a SQLite file that can always be rebuilt.

The markdown files and git history are the truth; the index is derived from them. `update_index` replaces one
edition's rows, so running it again never duplicates anything, and `reindex` rebuilds the whole file.

Tables:
- `sections`: full-text index (FTS5) of each `###` subsection, with its date, `##` section title and cited URLs.
- `state_rows`: each row of an edition's "The state table", so row timelines can be read across weeks.
- `watching`: each bullet of an edition's "Watching" list.
- `claims`: each model claim (M-), watching item (W-) and background story (B-) line of a run's change log, so a
  claim's status can be read across weeks. Only editions whose `state/runs/<date>/change_log.md` exists have any.
"""

import re
import sqlite3
from collections.abc import Iterator
from pathlib import Path
from typing import NamedTuple

from weekly_ai_briefing.config import HISTORY_DB, MARKDOWN_FOLDER, RUNS_FOLDER
from weekly_ai_briefing.edition.bottom_matter import split_bottom_matter
from weekly_ai_briefing.edition.files import list_briefings
from weekly_ai_briefing.pronunciation.markup import drop_pronouncers

FOOTNOTE_DEFINITION = re.compile(r"^\[\^(\d+)\]:[ \t]*(.*)$", re.MULTILINE)
FOOTNOTE_REFERENCE = re.compile(r"\[\^(\d+)\]")
URL = re.compile(r"\((https?://[^)\s]+)\)")
STATE_TABLE_HEADING = "the state table"
WATCHING_HEADING = "watching"
CLAIM_LINE = re.compile(r"^- ([MWB]-\d+) (.+?): (.*)$")  # "- M-08 Name: strengthened. Detail"
# "- Kept and widened W-07, now Name: detail"
VERB_LINE = re.compile(
    r"^- (Added|Dropped|Kept|Promoted|Merged|Rewritten|Dated|Unchanged|Revised|Widened)\b[^:]*?\b([MWB]-\d+)\b(.*)$",
)
CLAIM_SECTIONS = {"model changes", "watching list changes", "background changes"}
STATE_COLUMNS = {
    "row": "row",
    "latest shift": "latest_shift",
    "major trend": "major_trend",
    "direction": "direction",
    "regime": "regime",
    "introduced": "introduced",
    "takeaway": "takeaway",
}

SCHEMA = """
CREATE VIRTUAL TABLE IF NOT EXISTS sections USING fts5(
    date UNINDEXED, ord UNINDEXED, dimension, heading, body, sources UNINDEXED,
    tokenize = 'porter unicode61'
);
CREATE TABLE IF NOT EXISTS state_rows (
    date TEXT NOT NULL, row TEXT NOT NULL, latest_shift TEXT, major_trend TEXT,
    direction TEXT, regime TEXT, introduced TEXT, takeaway TEXT,
    PRIMARY KEY (date, row)
);
CREATE TABLE IF NOT EXISTS watching (
    date TEXT NOT NULL, ord INTEGER NOT NULL, text TEXT NOT NULL,
    PRIMARY KEY (date, ord)
);
CREATE TABLE IF NOT EXISTS claims (
    date TEXT NOT NULL, id TEXT NOT NULL, name TEXT NOT NULL, status TEXT NOT NULL, detail TEXT NOT NULL,
    PRIMARY KEY (date, id)
);
"""


class Chunk(NamedTuple):
    dimension: str  # the "##" title
    heading: str  # the "###" title; empty for text before the first one
    body: str
    sources: tuple[str, ...]  # URLs of the footnotes the body cites


class StateRow(NamedTuple):
    row: str
    latest_shift: str
    major_trend: str
    direction: str
    regime: str
    introduced: str
    takeaway: str


class ParsedEdition(NamedTuple):
    chunks: list[Chunk]
    state_rows: list[StateRow]
    watching: list[str]


class ClaimEntry(NamedTuple):
    id: str  # M-01, W-02 or B-03
    name: str
    status: str  # the first word after the colon: strengthened, holds, kept, updated, ...
    detail: str


class Hit(NamedTuple):
    date: str
    dimension: str
    heading: str
    snippet: str
    sources: str


def footnote_urls(markdown: str) -> dict[str, str]:
    """Maps footnote number to the first URL in its definition."""
    found: dict[str, str] = {}
    for number, text in FOOTNOTE_DEFINITION.findall(markdown):
        if url := URL.search(text):
            found[number] = url.group(1)
    return found


def split_chunks(markdown: str) -> Iterator[tuple[str, str, list[str]]]:
    """Yields (## title, ### title, lines) for each subsection; a "####" stays inside its "###"."""
    dimension, heading, lines = "", "", []
    for line in markdown.splitlines():
        if line.startswith("## ") or line.startswith("### "):
            yield dimension, heading, lines
            lines = []
            if line.startswith("## "):
                dimension, heading = line[3:].strip(), ""
            else:
                heading = line[4:].strip()
        else:
            lines.append(line)
    yield dimension, heading, lines


def table_rows(lines: list[str]) -> list[dict[str, str]]:
    """Reads the first markdown table of the lines into one dict per row, keyed by lowercased header."""
    table = [line for line in lines if line.startswith("|")]
    if len(table) < 3:
        return []
    cells = [[cell.strip() for cell in line.strip().strip("|").split("|")] for line in table]
    header = [cell.lower() for cell in cells[0]]
    return [dict(zip(header, row)) for row in cells[2:] if len(row) == len(header)]


def parse_edition(markdown: str) -> ParsedEdition:
    _, body = split_bottom_matter(markdown)
    body = drop_pronouncers(body)
    urls = footnote_urls(body)
    chunks: list[Chunk] = []
    state_rows: list[StateRow] = []
    watching: list[str] = []
    for dimension, heading, lines in split_chunks(FOOTNOTE_DEFINITION.sub("", body)):
        text = "\n".join(lines)
        cited = tuple(dict.fromkeys(urls[n] for n in FOOTNOTE_REFERENCE.findall(text) if n in urls))
        text = FOOTNOTE_REFERENCE.sub("", text).strip()
        if heading.lower() == STATE_TABLE_HEADING:
            for cells in table_rows(lines):
                state_rows.append(StateRow(*(cells.get(column, "") for column in STATE_COLUMNS)))
        elif heading.lower() == WATCHING_HEADING:
            watching.extend(FOOTNOTE_REFERENCE.sub("", line[2:]).strip() for line in lines if line.startswith("- "))
        if text:
            chunks.append(Chunk(dimension, heading, text, cited))
    return ParsedEdition(chunks, state_rows, watching)


def parse_change_log(markdown: str) -> list[ClaimEntry]:
    """Reads the claim, watching-item and background-story lines of a change log's per-item sections."""
    entries: list[ClaimEntry] = []
    for section, _, lines in split_chunks(markdown):
        if section.lower() not in CLAIM_SECTIONS:
            continue
        for line in lines:
            if match := CLAIM_LINE.match(line):
                claim_id, name, rest = match.groups()
                word = re.match(r"(\w+)(.*)", rest, re.DOTALL)
                status, detail = word.groups() if word else ("", rest)
                entries.append(ClaimEntry(claim_id, name, status.lower(), detail.lstrip(" ,.;:")))
            elif match := VERB_LINE.match(line):
                verb, claim_id, rest = match.groups()
                name, colon, after = rest.lstrip(" ,.;:").partition(": ")
                named = bool(colon) and name[:1].isupper()
                entries.append(
                    ClaimEntry(claim_id, name if named else "", verb.lower(), after if named else rest.strip()),
                )
    return entries


def connect(path: Path = HISTORY_DB) -> sqlite3.Connection:
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    connection.executescript(SCHEMA)
    return connection


def upsert_edition(connection: sqlite3.Connection, date: str, markdown: str, change_log: str = "") -> int:
    """Replaces the edition's rows with those parsed from its markdown and change log; returns the sections indexed."""
    parsed = parse_edition(markdown)
    with connection:
        for table in ("sections", "state_rows", "watching", "claims"):
            connection.execute(f"DELETE FROM {table} WHERE date = ?", (date,))
        connection.executemany(
            "INSERT INTO sections (date, ord, dimension, heading, body, sources) VALUES (?, ?, ?, ?, ?, ?)",
            [(date, i, c.dimension, c.heading, c.body, " ".join(c.sources)) for i, c in enumerate(parsed.chunks)],
        )
        connection.executemany(
            "INSERT INTO state_rows VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            [(date, *row) for row in parsed.state_rows],
        )
        connection.executemany(
            "INSERT INTO watching (date, ord, text) VALUES (?, ?, ?)",
            [(date, i, text) for i, text in enumerate(parsed.watching)],
        )
        connection.executemany(
            "INSERT OR REPLACE INTO claims VALUES (?, ?, ?, ?, ?)",
            [(date, *entry) for entry in parse_change_log(change_log)],
        )
    return len(parsed.chunks)


def read_change_log(date: str, runs: Path) -> str:
    path = runs / date / "change_log.md"
    return path.read_text(encoding="utf-8") if path.exists() else ""


def update_index(
    date: str,
    folder: Path = MARKDOWN_FOLDER,
    db_path: Path = HISTORY_DB,
    runs: Path = RUNS_FOLDER,
) -> int:
    """Indexes one edition and its run's change log, replacing whatever the index held for its date."""
    path = dict(list_briefings(folder)).get(date)
    if path is None:
        raise FileNotFoundError(f"No {date}-claude.md in {folder}")
    connection = connect(db_path)
    try:
        return upsert_edition(connection, date, path.read_text(encoding="utf-8"), read_change_log(date, runs))
    finally:
        connection.close()


def reindex(
    folder: Path = MARKDOWN_FOLDER,
    db_path: Path = HISTORY_DB,
    runs: Path = RUNS_FOLDER,
) -> list[tuple[str, int]]:
    """Deletes the index and rebuilds it from every edition, oldest first; returns (date, sections) for each."""
    db_path.unlink(missing_ok=True)
    connection = connect(db_path)
    try:
        return [
            (date, upsert_edition(connection, date, path.read_text(encoding="utf-8"), read_change_log(date, runs)))
            for date, path in sorted(list_briefings(folder))
        ]
    finally:
        connection.close()


def search(
    connection: sqlite3.Connection,
    query: str,
    *,
    dimension: str | None = None,
    since: str | None = None,
    until: str | None = None,
    limit: int = 10,
    chronological: bool = False,
) -> list[Hit]:
    """Full-text search of the subsections, best match first (or oldest first); the query is FTS5 syntax."""
    sql = (
        "SELECT date, dimension, heading, snippet(sections, 4, '[', ']', '…', 32), sources "
        "FROM sections WHERE sections MATCH ?"
    )
    params: list[str | int] = [query]
    if dimension:
        sql += " AND dimension LIKE ?"
        params.append(f"%{dimension}%")
    if since:
        sql += " AND date >= ?"
        params.append(since)
    if until:
        sql += " AND date <= ?"
        params.append(until)
    sql += " ORDER BY date, ord" if chronological else " ORDER BY rank"
    sql += " LIMIT ?"
    params.append(limit)
    try:
        return [Hit(*row) for row in connection.execute(sql, params)]
    except sqlite3.OperationalError as error:
        raise ValueError(f"cannot search for {query!r}: {error}") from error
