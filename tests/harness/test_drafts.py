from collections.abc import Callable
from pathlib import Path

import pytest
from conftest import DATE, MODEL, TABLE, draft, fact

from weekly_ai_briefing import __main__ as cli
from weekly_ai_briefing.harness import drafts as d


def check(run: Path, text: str, name: str = "D1.md") -> d.Report:
    path = run / "research_drafts" / name
    path.write_text(text, encoding="utf-8")
    return d.check_draft(path=path, date=DATE)


def test_a_complete_draft_has_no_problems(run: Path) -> None:
    assert check(run, draft(*(fact(f"D1-{n:02d}") for n in range(1, 9)))) == d.Report(problems=[], notes=[])


def test_a_draft_that_stopped_at_its_headings_is_caught(run: Path) -> None:
    report = check(run, "## Facts\n\n## Model check\n\n## Research limits\n")
    assert [problem.split("'")[1] for problem in report.problems[:3]] == [
        "## Facts",
        "## Model check",
        "## Research limits",
    ]
    assert report.problems[3] == "Model check has no line for: M-01"
    assert "0 facts" in report.notes[0]


def test_a_draft_cut_off_inside_a_fact_is_caught(run: Path) -> None:
    whole = draft(fact("D1-01"), fact("D1-02"))
    report = check(run, whole[: whole.rindex("- Bears on")])
    assert any("D1-02: missing or empty fields: Bears on, Change type" in problem for problem in report.problems)


@pytest.mark.parametrize(
    ("changes", "message"),
    [
        ({"Source_type": "primary (a filing)"}, "Source type is"),
        ({"Change_type": "acceleration"}, "without"),
        ({"Read": "read most of it; cache report.md"}, "Read must begin with"),
        ({"Read": "full document; fetched today"}, "names no cache file"),
        ({"Read": "full document; fetched today; cache report.md, other.md; caveat: see x.md"}, "other.md not found"),
        ({"Source": "Example, 2026"}, "no URL"),
        ({"Figures": ""}, "missing or empty fields: Figures"),
    ],
)
def test_a_badly_formed_field_is_named(run: Path, changes: dict[str, str], message: str) -> None:
    (problem,) = check(run, draft(fact("D1-01", **changes))).problems
    assert problem.startswith("D1-01: ") and message.replace("without", "is not 'level only'") in problem


def test_bold_field_names_and_a_byte_order_mark_are_accepted(run: Path) -> None:
    text = draft(fact("D1-01")).replace("- Fact:", "- **Fact:**").replace("- Figures:", "- **Figures**:")
    assert check(run, "\ufeff" + text).problems == []


def test_ids_must_be_the_drafts_own_and_unique(run: Path) -> None:
    problems = check(run, draft(fact("D1-01"), fact("D1-01"), fact("D2-01"))).problems
    assert problems == ["D1-01: used for 2 facts", "D2-01: ids here start with D1-"]


def test_items_are_assigned_by_dimension_not_by_words_in_parentheses() -> None:
    assert d.assigned_items(number=1, model=MODEL, table=TABLE) == (["M-01"], [])
    assert d.assigned_items(number=6, model=MODEL, table=TABLE) == (["M-02"], ["Memory prices"])


def test_a_row_one_draft_leaves_out_is_only_a_note(run: Path) -> None:
    report = check(run, draft(fact("D6-01"), checks="- M-02: read."), name="D6.md")
    assert report.problems == []
    assert "Memory prices" in report.notes[0]


def test_all_drafts_must_exist_and_together_test_every_item(seven_drafts: Callable[..., Path]) -> None:
    folder = seven_drafts()
    assert not any(report.problems for report in d.check_all_drafts(DATE).values())
    for path in folder.glob("D*.md"):
        path.write_text(path.read_text(encoding="utf-8").replace("- W-01: nothing.\n", ""), encoding="utf-8")
    (folder / "D7.md").unlink()
    reports = d.check_all_drafts(DATE)
    assert reports["D7.md"].problems == ["the draft does not exist"]
    assert reports["all drafts"].problems == ["no draft has a Model check line for: W-01"]


def test_the_command_fails_on_problems_only(run: Path, capsys: pytest.CaptureFixture[str]) -> None:
    path = run / "research_drafts" / "D1.md"
    path.write_text(draft(fact("D1-01")), encoding="utf-8")
    assert cli.main(["check-draft", DATE, str(path)]) == 0
    assert "note: 1 facts, under the floor of 8" in capsys.readouterr().out
    path.write_text("", encoding="utf-8")
    assert cli.main(["check-draft", DATE, str(path)]) == 1


def test_a_draft_or_sheet_over_its_limit_is_a_problem(run: Path) -> None:
    assert check(run, draft(*(fact(f"D1-{n:02d}") for n in range(1, 16)))).problems == []
    (problem,) = check(run, draft(*(fact(f"D1-{n:02d}") for n in range(1, 17)))).problems
    assert problem == "16 facts, over the limit of 15: drop the least consequential"
    sheet = run / "fact_sheet.md"
    for count, over in ((100, False), (101, True)):
        sheet.write_text(draft(*(fact(f"F-{n:02d}") for n in range(1, count + 1))), encoding="utf-8")
        problems = d.check_sheet(path=sheet, date=DATE).problems
        assert any("over the limit of 100" in found for found in problems) == over


def test_a_draft_is_checked_against_the_model_the_week_began_with(run: Path) -> None:
    (run / "current_model_before.md").write_text(MODEL, encoding="utf-8")
    claim = "### M-03 New claim\n\n- Dimensions: AI Technology.\n\n"
    (run.parent.parent / "current_model.md").write_text(
        MODEL.replace("## Watching", claim + "## Watching"),
        encoding="utf-8",
    )
    assert check(run, draft(fact("D1-01"))).problems == []


def test_progress_shows_what_each_worker_has_written(run: Path) -> None:
    folder = run / "research_drafts"
    (folder / "D1.md").write_text("## Checklist\n\n## Facts\n\n## Model check\n", encoding="utf-8")
    text = "## Checklist\n\n- C-01: read: D2-01\n\n" + draft(fact("D2-01"))
    (folder / "D2.md").write_text(text, encoding="utf-8")
    assert d.progress(DATE)[:3] == [
        "D1: not started",
        "D2: 1 facts, 1 checklist results, 1 model-check lines",
        "D3: not started",
    ]
