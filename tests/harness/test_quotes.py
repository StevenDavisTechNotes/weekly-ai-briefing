import argparse

# cspell:ignore cfar cthe  (a \u or \x escape run into the word after it)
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


SPLIT_SOURCE = (
    "Prices fell by 10% on a risk-adjusted  AI is shaping markets\n1 January, as cedents sought more  basis this year."
    " Commissions"
)


@pytest.mark.parametrize(
    ("quote", "source"),
    [
        ("SB 444 allows AI tools", "[<u>SB 444</u>](https://x.org/a) allows AI tools"),
        ("Prices fell by 10% on a risk-adjusted basis this year.", SPLIT_SOURCE),
        ("upward revisions to the outlook", "upward revisions to\n\n2\n\n\x0cthe outlook"),
    ],
)
def test_html_tags_columns_and_page_numbers_do_not_hide_a_quotation(quote: str, source: str) -> None:
    assert q.compare(fact=one(Source_text=f'"{quote}"'), source=source).quotes == []


def test_a_changed_figure_in_a_split_quotation_is_still_found() -> None:
    quote = "Prices fell by 20% on a risk-adjusted basis this year."
    assert q.compare(fact=one(Source_text=f'"{quote}"'), source=SPLIT_SOURCE).quotes == [quote]


@pytest.mark.parametrize(
    ("figures", "source"),
    [
        ("3.53; 3.56", "2026-12-24,3.53\n2026-12-30,3.56"),
        ("439.0", "4,390"),
    ],
)
def test_figures_are_read_from_csv_rows_and_in_another_unit(figures: str, source: str) -> None:
    assert q.compare(fact=one(Figures=figures), source=source).figures == []


def test_arithmetic_and_dates_without_a_year_are_not_stated_figures() -> None:
    figures = "12-24 close 55.5; 144.70 / 83 - 1 = 74.3 percent"
    assert q.stated_figures(one(Figures=figures)) == ["55.5"]


def test_a_formula_arxiv_gives_twice_is_found(run: Path) -> None:
    cache = Path("source_document_cache") / DATE
    url = "https://arxiv.org/html/1"
    (cache / "paper.md").write_text(f"URL: {url}\n\nonly 2.82.8 GPU-hours\n", encoding="utf-8")
    text = draft(
        fact("F-01", Figures="2.8", Source_text='"only 2.8 GPU-hours"', Source=f"arXiv, {url}", Read="paper.md"),
    )
    (run / "fact_sheet.md").write_text(text, encoding="utf-8")
    assert q.check_quotes(DATE) == (1, [])


def test_a_straight_quotation_may_hold_curly_marks_and_the_text_between_two_is_none() -> None:
    assert q.quotations('"an article on \u201cfar fewer people\u201d clicking through" (TechCrunch)') == [
        "an article on \u201cfar fewer people\u201d clicking through",
    ]
    text = '(1) "Output rose to 1,250 units" (Outlet) (2) "and the plant will close"'
    assert q.quotations(text) == ["Output rose to 1,250 units", "and the plant will close"]


def test_a_link_in_a_quotation_is_read_as_its_text_and_a_url_keeps_its_comma() -> None:
    quote = "rose in [Claude Opus](/results/opus) last week"
    assert q.compare(fact=one(Source_text=f'"{quote}"'), source=f"It {quote}.").quotes == []
    assert q.URL.findall("Outlet, https://x.org/a,_2026; https://x.org/b, and more") == [
        "https://x.org/a,_2026",
        "https://x.org/b",
    ]


def test_each_source_without_a_live_copy_is_read_from_research(run: Path) -> None:
    cache = Path("source_document_cache") / DATE
    other = "https://example.org/other"
    (cache / "other.md").write_text(f"URL: {other}\n\nThe plant will close next year.\n", encoding="utf-8")
    (cache / "verification").mkdir()
    (cache / "verification" / "report.md").write_text(
        f"URL: {URL}\n\nOutput rose to 1,250 units in November.\n",
        encoding="utf-8",
    )
    source_text = '"Output rose to 1,250 units in November." "The plant will close next year."'
    (run / "fact_sheet.md").write_text(
        draft(fact("F-01", Source=f"Example, {URL}; Other, {other}", Source_text=source_text)),
        encoding="utf-8",
    )
    assert q.check_quotes(DATE) == (1, [])


def test_ids_may_be_given_with_their_prefix() -> None:
    assert cli.number_range("F-21-F-40") == cli.number_range("F-21-40") == range(21, 41)
    assert cli.number_range("D1-03-D1-05") == range(3, 6)
    assert cli.number_range("7") == range(7, 8)
    with pytest.raises(argparse.ArgumentTypeError):
        cli.number_range("F-x")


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
