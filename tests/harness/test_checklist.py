# cspell:ignore cagents  (a \u escape run into the word after it)
from pathlib import Path

import pytest
from conftest import DATE, MODEL, TABLE, draft, fact

from weekly_ai_briefing.edition.checks import DIMENSIONS
from weekly_ai_briefing.harness import checklist as c
from weekly_ai_briefing.harness import drafts as d
from weekly_ai_briefing.harness import merging as m

STANDING = "## AI Technology\n\n- Lab pages: cards.\n\n## Economic Structural Change\n\n- BLS: releases.\n"
CALENDAR = """
## Test calendar

| Due | Item | What settles then |
|---|---|---|
| 2026-12-20 | M-02 Second claim | The reading |
| 2026-12-21 | W-01 Something new | The drop |
| 2027-02-01 | M-01 First claim | Too far off |
"""


def model() -> str:
    checks = "- Check each week: the board (its a; b columns); and the blog.\n"
    return MODEL.replace("### M-02", f"{checks}\n### M-02") + CALENDAR


def test_the_real_standing_sources_cover_every_dimension() -> None:
    found = c.sources(date=DATE, standing=c.STANDING_SOURCES.read_text(encoding="utf-8"), model="", table="")
    assert {source.dimension for source in found} == set(DIMENSIONS)


def test_claims_rows_and_due_tests_go_to_one_worker_each() -> None:
    found = c.sources(
        date=DATE,
        standing=STANDING,
        model=model(),
        table=TABLE.replace("- Why", "- Measure: DRAM.\n- Why"),
    )
    assert [(source.dimension, source.text) for source in found] == [
        ("AI Technology", "Lab pages: cards."),
        ("AI Technology", "M-01: the board (its a; b columns)"),
        ("AI Technology", "M-01: the blog"),
        ("Economic Structural Change", "BLS: releases."),
        ("Economic Structural Change", "Row Memory prices: DRAM."),
        ("Economic Structural Change", "Due 2026-12-20, M-02 Second claim: The reading"),
        (c.ANY_WORKER, "Due 2026-12-21, W-01 Something new: The drop"),
    ]


@pytest.fixture
def listed(run: Path) -> Path:
    found = c.sources(date=DATE, standing=STANDING, model=model(), table="")
    c.checklist_path(DATE).write_text(c.format_checklist(date=DATE, found=found), encoding="utf-8")
    return run


def test_a_draft_must_account_for_its_own_entries_only(listed: Path) -> None:
    path = listed / "research_drafts" / "D1.md"
    results = "## Checklist\n\n- C-01: read: D1-01\n- C-02: nothing new:\n\n"
    path.write_text(results + draft(fact("D1-01")), encoding="utf-8")
    assert d.check_draft(path=path, date=DATE).problems == [
        "Checklist has no result for: C-03",
        "Checklist results without the facts, latest item or attempts: C-02",
        "Checklist results on a claim's test that say nothing changed without quoting the source: C-02",
    ]


@pytest.mark.parametrize(
    ("result", "unquoted"),
    [
        ("nothing new: the board of 12-20", True),
        ("read: D1-02; bank B unchanged", True),
        ('nothing new: the board still says "payments are not permitted"', False),
        ("read: D1-02; bank B unchanged: \u201cagents may not sign in\u201d", False),
        ("could not be opened: HTTP 403, nothing new in search", False),
        ("read: D1-02", False),
    ],
)
def test_an_unchanged_reading_of_a_test_must_quote_its_source(result: str, unquoted: bool) -> None:
    expected = {"C-01": "Lab pages: cards.", "C-02": "M-01: the board"}
    text = f"## Checklist\n\n- C-01: nothing new: 12-01\n- C-02: {result}\n"
    assert bool(c.result_problems(draft=text, expected=expected)) == unquoted


def test_an_entry_for_any_dimension_must_be_in_some_draft(listed: Path, seven_drafts) -> None:
    folder = seven_drafts()
    problems = d.check_all_drafts(DATE)["all drafts"].problems
    assert problems == ["Checklist has no result for: C-06"]
    path = folder / "D4.md"
    path.write_text("## Checklist\n\n- C-06: read: D4-01\n\n" + path.read_text(encoding="utf-8"), encoding="utf-8")
    assert "all drafts" not in d.check_all_drafts(DATE)


def test_unopened_sources_reach_the_research_limits(listed: Path, seven_drafts) -> None:
    folder = seven_drafts()
    path = folder / "D1.md"
    line = "## Checklist\n\n- C-01: could not be opened: HTTP 403 twice.\n\n"
    path.write_text(line + path.read_text(encoding="utf-8"), encoding="utf-8")
    text = m.write_merged(DATE)[0].read_text(encoding="utf-8")
    assert "- Checklist source not opened: Lab pages: cards. Tried: HTTP 403 twice." in text
