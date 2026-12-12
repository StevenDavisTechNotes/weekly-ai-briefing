"""Week-by-week timelines read from the index: state table rows and watching-list bullets."""

import sqlite3

SHIFT_WIDTH = 220
DETAIL_WIDTH = 400


def dates_with_rows(connection: sqlite3.Connection) -> list[str]:
    return [date for (date,) in connection.execute("SELECT DISTINCT date FROM state_rows ORDER BY date")]


def clipped(text: str, width: int | None) -> str:
    return text if width is None or len(text) <= width else text[: width - 1].rstrip() + "…"


def state_matrix(connection: sqlite3.Connection) -> str:
    """One line per row: its direction in each edition, with the regime shown where it changes."""
    dates = dates_with_rows(connection)
    if not dates:
        return "No state table in the index; run `reindex`.\n"
    cells: dict[str, dict[str, tuple[str, str]]] = {}
    order: list[str] = []
    for date, row, direction, regime in connection.execute(
        "SELECT date, row, direction, regime FROM state_rows ORDER BY date, rowid",
    ):
        if row not in cells:
            order.append(row)
        cells.setdefault(row, {})[date] = (direction, regime)
    lines = ["| Row | " + " | ".join(dates) + " |", "|---|" + "---|" * len(dates)]
    for row in order:
        previous_regime = None
        shown: list[str] = []
        for date in dates:
            if date not in cells[row]:
                shown.append("")
                continue
            direction, regime = cells[row][date]
            changed = previous_regime is not None and regime != previous_regime
            shown.append(f"{direction} [{regime}]" if changed else direction)
            previous_regime = regime
        lines.append(f"| {row} | " + " | ".join(shown) + " |")
    return "\n".join(lines) + "\n"


def row_timeline(connection: sqlite3.Connection, name: str, *, full: bool = False) -> str:
    """Each state-table row whose name contains `name`, with its reading in every edition that had it."""
    rows = [
        row
        for (row,) in connection.execute(
            "SELECT row FROM state_rows WHERE row LIKE ? GROUP BY row ORDER BY MIN(date), MIN(rowid)",
            (f"%{name}%",),
        )
    ]
    if not rows:
        raise ValueError(f"no state table row matches {name!r}")
    width = None if full else SHIFT_WIDTH
    out: list[str] = []
    for row in rows:
        out.append(f"## {row}")
        previous = None
        for date, shift, trend, direction, regime, introduced, takeaway in connection.execute(
            "SELECT date, latest_shift, major_trend, direction, regime, introduced, takeaway "
            "FROM state_rows WHERE row = ? ORDER BY date",
            (row,),
        ):
            state = (direction, regime)
            mark = " (changed)" if previous is not None and state != previous else ""
            out.append(f"\n{date}  {direction} / {regime}{mark}  [introduced {introduced}]")
            out.append(f"  shift: {clipped(shift, width)}")
            out.append(f"  trend: {clipped(trend, width)}")
            out.append(f"  takeaway: {clipped(takeaway, width)}")
            previous = state
        out.append("")
    return "\n".join(out)


def watching_timeline(connection: sqlite3.Connection, name: str | None = None) -> str:
    """The watching-list bullets of every edition, oldest first, optionally only those mentioning `name`."""
    sql = "SELECT date, text FROM watching"
    params: tuple[str, ...] = ()
    if name:
        sql += " WHERE text LIKE ?"
        params = (f"%{name}%",)
    out: list[str] = []
    current = None
    for date, text in connection.execute(sql + " ORDER BY date, ord", params):
        if date != current:
            out.append(f"\n{date}")
            current = date
        out.append(f"- {text}")
    if not out:
        raise ValueError("no watching bullets match" + (f" {name!r}" if name else ""))
    return "\n".join(out).lstrip("\n") + "\n"


def claim_matrix(connection: sqlite3.Connection) -> str:
    """One line per claim, watching item or story: its status in each run's change log, under its latest name."""
    dates = [date for (date,) in connection.execute("SELECT DISTINCT date FROM claims ORDER BY date")]
    if not dates:
        return "No change logs in the index; run `reindex`.\n"
    statuses: dict[str, dict[str, str]] = {}
    names: dict[str, str] = {}
    for date, claim_id, name, status in connection.execute("SELECT date, id, name, status FROM claims ORDER BY date"):
        statuses.setdefault(claim_id, {})[date] = status
        names[claim_id] = name or names.get(claim_id, "")
    lines = ["| Id | Name | " + " | ".join(dates) + " |", "|---|---|" + "---|" * len(dates)]
    for claim_id in sorted(statuses, key=lambda i: (i[0], int(i[2:]))):
        cells = [statuses[claim_id].get(date, "") for date in dates]
        lines.append(f"| {claim_id} | {names[claim_id]} | " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


def claim_timeline(connection: sqlite3.Connection, name: str, *, full: bool = False) -> str:
    """Each claim whose id equals `name` or whose name in any week contains it, with its entry in every change log."""
    ids = [
        claim_id
        for (claim_id,) in connection.execute(
            "SELECT id FROM claims WHERE id = ? COLLATE NOCASE OR name LIKE ? GROUP BY id ORDER BY id",
            (name, f"%{name}%"),
        )
    ]
    if not ids:
        raise ValueError(f"no claim, watching item or story matches {name!r}")
    width = None if full else DETAIL_WIDTH
    out: list[str] = []
    for claim_id in ids:
        out.append(f"## {claim_id}")
        previous_name = None
        for date, claim_name, status, detail in connection.execute(
            "SELECT date, name, status, detail FROM claims WHERE id = ? ORDER BY date",
            (claim_id,),
        ):
            renamed = f" (was: {previous_name})" if claim_name and previous_name not in (None, claim_name) else ""
            out.append(f"\n{date}  {status}  {claim_name}{renamed}".rstrip())
            out.append(f"  {clipped(detail, width)}")
            previous_name = claim_name or previous_name
        out.append("")
    return "\n".join(out)
