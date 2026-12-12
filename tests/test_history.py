from pathlib import Path

import pytest

from weekly_ai_briefing import __main__ as cli
from weekly_ai_briefing.history import index, trend


def edition(direction: str = "steady", regime: str = "n/a", extra: str = "") -> str:
    return f"""## Orientation: The Five Signals

- First, {{Nscale|ɛnskˈeɪl}} paused a campus.[^1]

## Institutional Financial Services

### Private credit begins to price

Retail investors pulled money from private credit funds.[^1][^2] {extra}

### Banks hedge

Lenders sought risk transfers.

## Strategic Mental Model Shifts

### Watching

- Who carries data-center credit risk, slow lane, first: widened.[^2]

### The state table

| Row | Latest shift | Major trend | Direction | Regime | Introduced | Takeaway |
|---|---|---|---|---|---|---|
| AI credit window | Oracle CDS 398 bp | widening | {direction} | {regime} | 2026-10-03 | Watch hedging. |
| Memory prices | DRAM spot down | shortage | steady | n/a | 2026-09-27 | Contract price next. |

## Source Notes and Attribution

### Footnotes

[^1]: [Bloomberg, SMBC hedge (2026-12-10)](https://example.com/smbc)
[^2]: [ICE outlook (2026-12)](https://example.com/ice)

---
title: "A headline"
publication_date: 2026-12-12
survey_begin_date: 2026-12-05
survey_last_date: 2026-12-11
summary: "A summary."
---
"""


CHANGE_LOG = """# Change log

## Model changes

- M-08 The AI capital stack is a closed loop: strengthened. Fed staff named circular financing.
- M-11 Cryptographic migration runs on a policy clock: revised, still provisional. Old text changed.

## Watching list changes

- W-02 Customers as lenders to compute suppliers, now "Who carries data-center credit risk": kept, widened.
- Dropped W-04 AI-assisted findings expire and converge: no second study in four weeks.
- Kept W-08 and gave it a dated test: first classical challenge.
- Dropped: none. Promoted: none.

## Continuing shifts

- M-08: continued.
"""


@pytest.fixture
def connection(tmp_path: Path):
    connection = index.connect(tmp_path / "history.sqlite")
    yield connection
    connection.close()


def test_sections_drop_footnotes_and_bottom_matter_but_keep_the_cited_urls():
    parsed = index.parse_edition(edition())
    by_heading = {chunk.heading: chunk for chunk in parsed.chunks}
    credit = by_heading["Private credit begins to price"]
    assert "[^" not in credit.body
    assert credit.sources == ("https://example.com/smbc", "https://example.com/ice")
    assert credit.dimension == "Institutional Financial Services"
    assert "Footnotes" not in by_heading
    assert all("publication_date" not in chunk.body for chunk in parsed.chunks)
    assert "Nscale" in parsed.chunks[0].body and "ɛnskˈeɪl" not in parsed.chunks[0].body


def test_state_rows_and_watching_bullets_are_parsed():
    parsed = index.parse_edition(edition(direction="accelerating", regime="pricing"))
    credit = parsed.state_rows[0]
    assert (credit.row, credit.direction, credit.regime, credit.introduced) == (
        "AI credit window",
        "accelerating",
        "pricing",
        "2026-10-03",
    )
    assert parsed.watching == ["Who carries data-center credit risk, slow lane, first: widened."]


def test_indexing_an_edition_again_replaces_its_rows(connection):
    index.upsert_edition(connection, "2026-12-12", edition(extra="Old words zebra."))
    index.upsert_edition(connection, "2026-12-12", edition(extra="New words."))
    assert index.search(connection, "zebra") == []
    assert len(index.search(connection, "private credit")) == 1
    assert connection.execute("SELECT COUNT(*) FROM state_rows").fetchone() == (2,)
    assert connection.execute("SELECT COUNT(*) FROM watching").fetchone() == (1,)


def test_search_filters_by_date_and_section_and_stems_words(connection):
    index.upsert_edition(connection, "2026-12-05", edition())
    index.upsert_edition(connection, "2026-12-12", edition())
    assert [hit.date for hit in index.search(connection, "lenders", chronological=True)] == [
        "2026-12-05",
        "2026-12-12",
    ]
    assert [hit.date for hit in index.search(connection, "lender", since="2026-12-10")] == ["2026-12-12"]
    assert index.search(connection, "lender", dimension="Quantum") == []
    assert index.search(connection, "lender", dimension="financial")[0].heading == "Banks hedge"


def test_a_malformed_search_is_reported_not_raised_as_a_database_error(connection):
    with pytest.raises(ValueError, match="cannot search"):
        index.search(connection, '"unclosed')


def test_reindex_rebuilds_from_the_editions_and_ignores_other_files(tmp_path):
    folder = tmp_path / "editions"
    folder.mkdir()
    (folder / "2026-12-05-claude.md").write_text(edition(), encoding="utf-8")
    (folder / "2026-12-12-claude.md").write_text(edition(), encoding="utf-8")
    (folder / "statement_of_intent.md").write_text("# x", encoding="utf-8")
    db = tmp_path / "history.sqlite"
    db.write_text("not a database", encoding="utf-8")
    assert [date for date, _ in index.reindex(folder, db)] == ["2026-12-05", "2026-12-12"]
    assert index.update_index("2026-12-12", folder, db) > 0
    with pytest.raises(FileNotFoundError):
        index.update_index("2026-01-01", folder, db)


def test_state_matrix_shows_direction_per_week_and_marks_regime_changes(connection):
    index.upsert_edition(connection, "2026-12-05", edition(direction="steady", regime="n/a"))
    index.upsert_edition(connection, "2026-12-12", edition(direction="accelerating", regime="pricing"))
    lines = trend.state_matrix(connection).splitlines()
    assert lines[0] == "| Row | 2026-12-05 | 2026-12-12 |"
    assert "| AI credit window | steady | accelerating [pricing] |" in lines
    assert "| Memory prices | steady | steady |" in lines


def test_row_timeline_matches_part_of_a_name_and_flags_changes(connection):
    index.upsert_edition(connection, "2026-12-05", edition(direction="steady"))
    index.upsert_edition(connection, "2026-12-12", edition(direction="accelerating"))
    text = trend.row_timeline(connection, "credit")
    assert text.index("2026-12-05  steady") < text.index("2026-12-12  accelerating / n/a (changed)")
    assert "Memory" not in text
    with pytest.raises(ValueError, match="no state table row"):
        trend.row_timeline(connection, "nothing like this")


def test_watching_timeline_filters_by_text(connection):
    index.upsert_edition(connection, "2026-12-12", edition())
    assert "- Who carries data-center credit risk" in trend.watching_timeline(connection, "credit risk")
    with pytest.raises(ValueError, match="no watching bullets"):
        trend.watching_timeline(connection, "humanoid")


def test_search_and_trend_commands_ask_for_the_index_to_be_built(tmp_path, monkeypatch):
    monkeypatch.setattr(cli, "HISTORY_DB", tmp_path / "missing.sqlite")
    assert cli.main(["search", "credit"]) == 1
    assert cli.main(["trend"]) == 1


def test_change_log_lines_become_claims_with_a_status_word_and_detail():
    entries = {entry.id: entry for entry in index.parse_change_log(CHANGE_LOG)}
    assert sorted(entries) == ["M-08", "M-11", "W-02", "W-04", "W-08"]
    assert (entries["W-04"].status, entries["W-04"].name) == ("dropped", "AI-assisted findings expire and converge")
    assert (entries["W-08"].status, entries["W-08"].name) == ("kept", "")
    assert entries["M-08"].name == "The AI capital stack is a closed loop"
    assert (entries["M-11"].status, entries["M-11"].detail) == ("revised", "still provisional. Old text changed.")
    assert entries["W-02"].name.endswith('now "Who carries data-center credit risk"')


def test_claim_timelines_follow_an_id_across_weeks_and_renames(connection):
    index.upsert_edition(connection, "2026-12-05", edition(), CHANGE_LOG)
    renamed = CHANGE_LOG.replace("Customers as lenders to compute suppliers", "Credit risk beyond the labs")
    index.upsert_edition(connection, "2026-12-12", edition(), renamed.replace("strengthened", "holds"))
    matrix = trend.claim_matrix(connection).splitlines()
    assert "| M-08 | The AI capital stack is a closed loop | strengthened | holds |" in matrix
    assert matrix.index(next(line for line in matrix if line.startswith("| M-11"))) < matrix.index(
        next(line for line in matrix if line.startswith("| W-02")),
    )
    text = trend.claim_timeline(connection, "customers as lenders")
    assert "2026-12-12  kept  Credit risk beyond the labs" in text
    assert "(was: Customers as lenders" in text
    assert trend.claim_timeline(connection, "m-08").count("2026-12") == 2
    with pytest.raises(ValueError, match="no claim"):
        trend.claim_timeline(connection, "unrelated")


def test_reindex_reads_the_change_log_of_each_run(tmp_path):
    folder, runs = tmp_path / "editions", tmp_path / "runs"
    folder.mkdir()
    (runs / "2026-12-12").mkdir(parents=True)
    (folder / "2026-12-05-claude.md").write_text(edition(), encoding="utf-8")
    (folder / "2026-12-12-claude.md").write_text(edition(), encoding="utf-8")
    (runs / "2026-12-12" / "change_log.md").write_text(CHANGE_LOG, encoding="utf-8")
    db = tmp_path / "history.sqlite"
    index.reindex(folder, db, runs)
    connection = index.connect(db)
    assert connection.execute("SELECT DISTINCT date FROM claims").fetchall() == [("2026-12-12",)]
    connection.close()
