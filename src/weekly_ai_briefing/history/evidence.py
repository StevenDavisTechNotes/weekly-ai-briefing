"""The evidence ledger: what each week's facts say for and against each claim of the mental model.

The record is text in git, state/evidence/<edition date>.jsonl, one JSON object to a line. Lines are only ever added:
an entry found wrong later is named in the `supersedes` list of the entry that replaces it. state/evidence/legs.json
names the legs of each claim, the separate things it rests on. The SQLite tables are derived and refreshed whenever
they are opened. state/README.md describes the fields.

Every fact that names a claim is either in the ledger or listed with a reason in state/evidence/left_out/, so that
nothing is passed over silently. Readings of a claim's own test go under the reserved leg `test`, whatever their weight.

A dossier is the evidence on one claim cut to a readable length. It is chosen so that a run of similar headlines cannot
push out the rest: reports of one event count once, evidence against the claim and each leg have places reserved, and
the remaining places go to the months in turn.
"""

import json
import re
import sqlite3
import subprocess
from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass, replace
from pathlib import Path

from weekly_ai_briefing.config import EVIDENCE_FOLDER, HISTORY_DB, RUNS_FOLDER, STATE_FOLDER
from weekly_ai_briefing.history import facts

CURRENT_MODEL = STATE_FOLDER / "current_model.md"
STANCES = ("supports", "contradicts", "mixed")
WEIGHTS = ("strong", "moderate", "weak")
REQUIRED = ("claim", "ref", "leg", "stance", "weight", "event", "text", "source")
# A fact of that edition's run, or evidence taken from its text; a date in front means an older edition's.
REF = re.compile(r"(?:(?P<date>\d{4}-\d{2}-\d{2})/)?(?P<item>[FE]-\d+)")
TEST_LEG = "test"  # every claim has it, without being listed in legs.json
TEST_READINGS_SHOWN = 6
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
AGAINST_SHARE = 3  # one place in three is reserved for evidence against the claim

SCHEMA = """
CREATE TABLE evidence (
    id TEXT PRIMARY KEY, date TEXT NOT NULL, claim TEXT NOT NULL, ref TEXT NOT NULL, leg TEXT NOT NULL,
    stance TEXT NOT NULL, weight TEXT NOT NULL, event TEXT NOT NULL, text TEXT NOT NULL, source TEXT NOT NULL,
    seen TEXT NOT NULL, item TEXT NOT NULL, superseded INTEGER NOT NULL
)
"""
LOCK_SECONDS = 60  # several sessions may refresh the index at once


@dataclass(frozen=True)
class Entry:
    date: str
    claim: str
    ref: str
    leg: str
    stance: str
    weight: str
    event: str
    text: str
    source: str
    supersedes: tuple[str, ...] = ()
    revision: int = 1  # 2 and up for a replacement of an entry with the same claim, date, fact and leg

    @property
    def id(self) -> str:
        base = f"{self.claim}/{self.date}/{self.ref}/{self.leg}"
        return base if self.revision == 1 else f"{base}/{self.revision}"

    @property
    def seen(self) -> str:
        """The edition that first had the fact, which is older than the entry when an old fact was linked later."""
        match = REF.fullmatch(self.ref)
        return match["date"] or self.date if match else self.date

    @property
    def item(self) -> str:
        """The fact's own number, F-nn or E-nn."""
        return self.ref.rpartition("/")[2]


@dataclass(frozen=True)
class LeftOut:
    """A fact that names a claim but is no evidence on it."""

    date: str
    claim: str
    ref: str
    reason: str
    supersedes: tuple[str, ...] = ()


@dataclass(frozen=True)
class Item:
    """The reports of one event that point the same way on one leg, shown by the weightiest and newest of them."""

    shown: Entry
    reports: int
    first: str

    @property
    def rank(self) -> int:
        return WEIGHTS.index(self.shown.weight)

    @property
    def is_support(self) -> bool:
        return self.shown.stance == "supports"

    @property
    def month(self) -> str:
        return self.first[:7]


def parse_line(date: str, line: str) -> Entry:
    values = json.loads(line)
    missing = [name for name in REQUIRED if not isinstance(values.get(name), str) or not values[name].strip()]
    unknown = sorted(values.keys() - {*REQUIRED, "supersedes"})
    if missing or unknown:
        raise ValueError(f"missing: {', '.join(missing) or 'none'}; unknown: {', '.join(unknown) or 'none'}")
    return Entry(date=date, **{name: values[name] for name in REQUIRED}, supersedes=tuple(values.get("supersedes", ())))


def number_revisions(entries: list[Entry]) -> list[Entry]:
    """Gives an entry that supersedes an earlier one of its own claim, date, fact and leg the next id.

    A repeat that does not name the entry before it keeps that entry's id, so that `check` reports it.
    """
    latest: dict[str, Entry] = {}
    numbered = []
    for entry in entries:
        previous = latest.get(entry.id)
        if previous is not None and previous.id in entry.supersedes:
            entry = replace(entry, revision=previous.revision + 1)
        latest[replace(entry, revision=1).id] = entry
        numbered.append(entry)
    return numbered


def ledger_files(folder: Path) -> list[Path]:
    return sorted(folder.glob("????-??-??.jsonl"))


def read_ledger(folder: Path = EVIDENCE_FOLDER) -> list[Entry]:
    """Every entry, oldest edition first."""
    entries = []
    for path in ledger_files(folder):
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            try:
                entries.append(parse_line(date=path.stem, line=line))
            except ValueError as error:
                raise ValueError(f"{path.name} line {number}: {error}") from error
    return number_revisions(entries)


def read_left_out(folder: Path = EVIDENCE_FOLDER) -> list[LeftOut]:
    """Every fact left out, oldest edition first."""
    found = []
    for path in ledger_files(folder / "left_out"):
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            values = json.loads(line)
            if not all(
                isinstance(values.get(name), str) and values[name].strip() for name in ("claim", "ref", "reason")
            ):
                raise ValueError(f"left_out/{path.name} line {number}: claim, ref and reason are all needed")
            supersedes = tuple(values.pop("supersedes", ()))
            found.append(LeftOut(date=path.stem, **values, supersedes=supersedes))
    return found


def read_legs(folder: Path = EVIDENCE_FOLDER) -> dict[str, dict[str, str]]:
    """The legs of each claim: short name to description."""
    return json.loads((folder / "legs.json").read_text(encoding="utf-8"))


def current_claims() -> list[str]:
    """The ids of the claims the model holds now."""
    return re.findall(r"^### (M-\d+) ", CURRENT_MODEL.read_text(encoding="utf-8"), re.MULTILINE)


def entry_problems(entry: Entry, legs: dict[str, dict[str, str]], known: set[str], run_facts: set[str]) -> list[str]:
    """What is wrong with one entry, given the ids of all entries and of its run's usable facts."""
    problems = []
    if entry.claim not in legs:
        problems.append(f"legs.json has no claim {entry.claim}")
    elif entry.leg != TEST_LEG and entry.leg not in legs[entry.claim]:
        problems.append(f"{entry.claim} has no leg {entry.leg!r}")
    if entry.stance not in STANCES:
        problems.append(f"stance {entry.stance!r} is not one of {', '.join(STANCES)}")
    if entry.weight not in WEIGHTS:
        problems.append(f"weight {entry.weight!r} is not one of {', '.join(WEIGHTS)}")
    if not SLUG.fullmatch(entry.event):
        problems.append(f"event {entry.event!r} is not lowercase words joined by hyphens")
    if not REF.fullmatch(entry.ref):
        problems.append(f"ref {entry.ref!r} is not F-nn or E-nn, with or without an older edition's date before it")
    elif entry.seen > entry.date:
        problems.append(f"{entry.ref} is newer than the entry")
    elif entry.item.startswith("F-") and entry.item not in run_facts:
        problems.append(f"{entry.ref} is not a usable fact of that run")
    problems += [f"supersedes {name}, which does not exist" for name in entry.supersedes if name not in known]
    return problems


def check(entries: list[Entry], legs: dict[str, dict[str, str]], run_facts: Iterable[tuple[str, str]]) -> list[str]:
    """Problems in the ledger; `run_facts` are the (date, id) of the facts that may be cited as evidence."""
    ids = Counter(entry.id for entry in entries)
    by_date: dict[str, set[str]] = {}
    for date, fact in run_facts:
        by_date.setdefault(date, set()).add(fact)
    problems = [f"{name}: recorded {count} times" for name, count in ids.items() if count > 1]
    for entry in entries:
        found = entry_problems(entry=entry, legs=legs, known=set(ids), run_facts=by_date.get(entry.seen, set()))
        problems += [f"{entry.id}: {problem}" for problem in found]
    return problems


def coverage_problems(
    entries: list[Entry],
    left_out: list[LeftOut],
    named: Iterable[tuple[str, str, str]],
    legs: Iterable[str],
) -> list[str]:
    """Facts naming a claim that are neither recorded nor left out; `named` are (date, id, claims) of usable facts."""
    settled = {(entry.claim, entry.seen, entry.item) for entry in entries}
    settled |= {(left.claim, left.date, left.ref) for left in left_out}
    open_facts: dict[tuple[str, str], list[str]] = {}
    covered = set(legs)
    for date, fact, claims in named:
        for claim in claims.split():
            if claim in covered and (claim, date, fact) not in settled:
                open_facts.setdefault((date, claim), []).append(fact)
    known = {entry.id for entry in entries}
    problems = [
        f"{date} {claim}: neither recorded nor left out: {', '.join(found)}"
        for (date, claim), found in sorted(open_facts.items())
    ]
    problems += [
        f"left_out {left.claim}/{left.date}/{left.ref}: supersedes {name}, which does not exist"
        for left in left_out
        for name in left.supersedes
        if name not in known
    ]
    return problems


def removed_lines(folder: Path = EVIDENCE_FOLDER) -> list[str]:
    """Ledger lines of the last commit that are gone or changed; entries may only be added."""
    listed = subprocess.run(
        ["git", "ls-tree", "-r", "--name-only", "HEAD", f"{folder.as_posix()}/"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    problems = []
    for name in listed.stdout.splitlines():
        if not name.endswith(".jsonl"):
            continue
        shown = subprocess.run(["git", "show", f"HEAD:{name}"], capture_output=True, encoding="utf-8", check=True)
        path = Path(name)
        now = set(path.read_text(encoding="utf-8").splitlines()) if path.is_file() else set()
        if lost := sum(line not in now for line in shown.stdout.splitlines()):
            problems.append(
                f"{path.name}: {lost} committed line(s) changed or removed; add a superseding entry instead",
            )
    return problems


def open_index(
    db_path: Path = HISTORY_DB,
    folder: Path = EVIDENCE_FOLDER,
    runs: Path = RUNS_FOLDER,
) -> sqlite3.Connection:
    """The index with the evidence and fact tables brought up to date."""
    entries = read_ledger(folder)
    replaced = {name for found in (*entries, *read_left_out(folder)) for name in found.supersedes}
    db_path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(db_path, timeout=LOCK_SECONDS)
    with connection:
        # One transaction, so that another session never sees the tables missing or half filled.
        connection.execute("BEGIN IMMEDIATE")
        connection.execute("DROP TABLE IF EXISTS evidence")
        connection.execute(SCHEMA)
        connection.executemany(
            "INSERT OR IGNORE INTO evidence VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            [
                (
                    *(e.id, e.date, e.claim, e.ref, e.leg, e.stance, e.weight, e.event, e.text, e.source),
                    *(e.seen, e.item, e.id in replaced),
                )
                for e in entries
            ],
        )
        facts.refresh(connection=connection, runs=runs)
    return connection


def items_of(connection: sqlite3.Connection, claim: str) -> list[Item]:
    """The claim's current evidence, one item for each event, stance and leg, oldest first."""
    rows = connection.execute(
        "SELECT date, claim, ref, leg, stance, weight, event, text, source FROM evidence"
        " WHERE claim = ? AND NOT superseded ORDER BY seen, item",
        (claim,),
    )
    groups: dict[tuple[str, str, str], list[Entry]] = {}
    for row in rows:
        entry = Entry(*row)
        groups.setdefault((entry.event, entry.stance, entry.leg), []).append(entry)
    return [
        Item(
            shown=min(reversed(group), key=lambda entry: WEIGHTS.index(entry.weight)),
            reports=len(group),
            first=group[0].seen,
        )
        for group in groups.values()
    ]


def choose(items: list[Item], limit: int) -> list[Item]:
    """At most `limit` items: evidence against first, then the best support of each leg, then the months in turn.

    Each choice goes to the leg with the fewest items so far, so that no leg crowds out another.
    """
    ranked = sorted(items, key=lambda item: (item.rank, item.first))
    chosen: list[Item] = []
    shown: Counter[tuple[bool, str]] = Counter()

    def take(pool: list[Item], sides: tuple[bool, ...]) -> None:
        """Moves the weightiest item of the leg least shown, counting the given sides, from the pool to the choice."""
        best = min(pool, key=lambda item: (sum(shown[side, item.shown.leg] for side in sides), item.rank))
        shown[best.is_support, best.shown.leg] += 1
        chosen.append(best)
        pool.remove(best)

    against = [item for item in ranked if not item.is_support]
    support = [item for item in ranked if item.is_support]
    while against and len(chosen) < limit // AGAINST_SHARE:
        take(pool=against, sides=(False,))
    for _ in {item.shown.leg for item in support}:
        if len(chosen) < limit:
            take(pool=support, sides=(True,))
    by_month: dict[str, list[Item]] = {}
    for item in [*against, *support]:
        by_month.setdefault(item.month, []).append(item)
    while len(chosen) < limit and any(by_month.values()):
        for month in sorted(by_month):
            if by_month[month] and len(chosen) < limit:
                take(pool=by_month[month], sides=(True, False))
    return chosen


def item_line(item: Item) -> str:
    entry = item.shown
    reports = f"; {item.reports} reports since {item.first}" if item.reports > 1 else ""
    mixed = "mixed, " if entry.stance == "mixed" else ""
    return f"- [{mixed}{entry.weight}] {entry.text} ({entry.seen} {entry.item}{reports})"


def dossier(connection: sqlite3.Connection, claim: str, legs: dict[str, str], limit: int) -> str:
    """The claim's evidence as markdown: counts of events, then the chosen items, evidence against first."""
    items = items_of(connection=connection, claim=claim)
    if not items:
        raise ValueError(f"the ledger has no evidence on {claim}")
    readings = [item for item in items if item.shown.leg == TEST_LEG]
    items = [item for item in items if item.shown.leg != TEST_LEG]
    chosen = choose(items=items, limit=limit)
    counts = Counter((item.shown.leg, item.shown.stance) for item in items)
    months = Counter(item.month for item in items)
    lines = [
        f"# Evidence on {claim}",
        "",
        f"{len(items)} items, {len(chosen)} shown; an event counts once for each leg it bears on. Counts show"
        " coverage, not strength: research looks for evidence on our own claims, so support is easier to collect.",
        "",
        "| Leg | Supports | Contradicts | Mixed |",
        "|---|---|---|---|",
        *(f"| {leg} | {' | '.join(str(counts[leg, stance]) for stance in STANCES)} |" for leg in legs),
        "",
        f"Events by month first seen: {', '.join(f'{month} {n}' for month, n in sorted(months.items()))}.",
        "",
        "## Readings of the claim's test",
        "",
    ]
    latest_in_favor = [item for item in readings if item.is_support][-TEST_READINGS_SHOWN:]
    shown_readings = [item for item in readings if not item.is_support or item in latest_in_favor]
    if len(shown_readings) < len(readings):
        lines.append(f"- {len(readings) - len(shown_readings)} older readings in the claim's favor not shown.")
    lines += [f"{item_line(item)} It {item.shown.stance} the claim." for item in shown_readings]
    if not readings:
        lines.append("- None recorded.")
    lines += ["", "## Against the claim", ""]
    against = [item for item in chosen if not item.is_support]
    lines += [f"{item_line(item)} Leg: {item.shown.leg}." for item in sorted(against, key=lambda item: item.first)]
    if not against:
        lines.append("- Nothing recorded. That may mean nobody looked.")
    for leg, description in legs.items():
        shown = [item for item in chosen if item.is_support and item.shown.leg == leg]
        left = counts[leg, "supports"] - len(shown)
        lines += ["", f"## {leg}: {description}", ""]
        lines += [item_line(item) for item in sorted(shown, key=lambda item: item.first)] or ["- No support recorded."]
        if left:
            lines.append(f"- {left} more not shown.")
    return "\n".join(lines) + "\n"
