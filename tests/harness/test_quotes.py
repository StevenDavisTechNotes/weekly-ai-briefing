from pathlib import Path

import pytest
from conftest import DATE, URL, draft, fact

from weekly_ai_briefing import __main__ as cli
from weekly_ai_briefing.harness import quotes as q
from weekly_ai_briefing.harness.drafts import DraftFact, parse_facts


def one(**changes: str) -> DraftFact:
    return parse_facts(draft(fact("F-01", **changes)))[0]


@pytest.mark.parametrize(
    ("quote", "source"),
    [
        ("Output rose to 1,250 units", "Output **rose** to\n1,250 units"),
        (
            "The House passed the act 331-0 Monday",
            "passed? The House passed the act [331-0](https://x.org/v_(1)) Monday",
        ),
        ("an error rate of \u22481.6\u00d710^-4 for both", r"an error rate of $\approx1.6\times10^{-4}$ for both"),
        (
            "The company ... will close the plant [in Ohio] next year",
            "The company, he said, will close the plant there next year",
        ),
        ("guidance issued by the U.S. government", "guidance issued by the [U.S. government](https://x.org/a)"),
    ],
)
def test_layout_markup_and_omissions_do_not_hide_a_quotation(quote: str, source: str) -> None:
    assert q.compare(fact=one(Source_text=f'"{quote}"'), source=source).quotes == []


def test_a_reworded_quotation_and_a_changed_figure_are_found() -> None:
    finding = q.compare(fact=one(), source="Output climbed to 1,520 units in November.")
    assert finding.quotes == ["Output rose to 1,250 units in November."]
    assert finding.figures == ["1,250"]


def test_only_figures_a_source_should_state_are_compared() -> None:
    figures = "4.10%; 1,250 units on 2026-11-25; 9 of 12 funds in 2026; gap 77 (derived: 90 - 13); see F-88 and M-14"
    assert q.stated_figures(one(Figures=figures)) == ["4.10", "1,250"]
    assert q.compare(fact=one(Figures="4.10%", Source_text="none"), source="4.1 percent").figures == []


def test_the_live_copy_is_preferred_and_a_missing_one_reported(run: Path) -> None:
    text = draft(fact("F-01"), fact("F-02", Source="Other, https://example.org/other", Read="not read"))
    (run / "fact_sheet.md").write_text(text, encoding="utf-8")
    assert q.check_quotes(DATE) == (2, [q.Finding(id="F-02", quotes=[], figures=[], no_copy=True)])
    live = Path("source_document_cache") / DATE / "verification"
    live.mkdir()
    (live / "report.md").write_text(f"URL: {URL}\n\nThe page now says something else.\n", encoding="utf-8")
    _, findings = q.check_quotes(DATE, numbers=range(1, 2))
    assert [finding.figures for finding in findings] == [["1,250"]]


def test_the_command_takes_a_draft_and_a_range(run: Path, capsys: pytest.CaptureFixture[str]) -> None:
    path = run / "research_drafts" / "D1.md"
    path.write_text(draft(fact("D1-01"), fact("D1-02"), fact("D1-03")), encoding="utf-8")
    assert cli.main(["check-quotes", DATE, str(path), "--facts", "2-3"]) == 0
    assert capsys.readouterr().out == "2 facts checked, 0 to look at first\n"
    assert cli.main(["check-quotes", DATE, str(path), "--facts", "9"]) == 1
