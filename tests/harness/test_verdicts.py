from pathlib import Path

import pytest
from conftest import DATE, draft, fact

from weekly_ai_briefing import __main__ as cli
from weekly_ai_briefing.generation.verified_facts import build
from weekly_ai_briefing.harness import verdicts as v
from weekly_ai_briefing.harness.drafts import clean

SHEET = draft(fact("F-01"), fact("F-02"), fact("F-03"))
FIRST = """## Verdicts

- F-01: confirmed. Re-read.
- F-02: corrected. 1,520, not 1,250,
  per the table.

## Fact corrections

### F-02
- Figures: 1,520 units

## Flags

- F-02: single source.
"""
SECOND = """## Verdicts

- **F-03**: dropped. Noise.

## Flags

None.
"""


def merged(*texts: str) -> v.MergedVerdicts:
    return v.merge(
        date=DATE,
        sheet=SHEET,
        texts={f"V{n}.md": clean(text) for n, text in enumerate(texts, 1)},
        source_mix=["- Source types: primary 3."],
    )


def test_slices_are_joined_in_fact_order_and_the_result_applies() -> None:
    result = merged(SECOND, FIRST)
    assert result.problems == []
    assert result.counts == {"confirmed": 1, "corrected": 1, "dropped": 1}
    assert result.text.index("- F-01:") < result.text.index("- F-02:") < result.text.index("- F-03:")
    assert "1,520, not 1,250,\n  per the table." in result.text
    assert "None." not in result.text and "- F-02: single source." in result.text
    assert "- Figures: 1,520 units" in build(fact_sheet=SHEET, verification=result.text)


@pytest.mark.parametrize(
    ("first", "second", "message"),
    [
        (FIRST, "## Verdicts\n", "no verdict for: F-03"),
        (FIRST, SECOND + "\n## Fact corrections\n\n### F-09\n- Fact: x\n", "not in the fact sheet: F-09"),
        (FIRST, SECOND.replace("- **F-03**", "- F-01: dropped. No.\n- **F-03**"), "second, different verdict"),
        (FIRST.replace("### F-02\n- Figures: 1,520 units\n", ""), SECOND, "without a correction block: F-02"),
        (FIRST.replace("F-02: corrected", "F-02: confirmed"), SECOND, "verdict is not corrected: F-02"),
        (FIRST.replace("- Figures: 1,520", "- Numbers: 1,520"), SECOND, "field 'Numbers'"),
        (FIRST.replace("- Figures: 1,520 units", "Figures are 1,520."), SECOND, "no '- Field: text' lines"),
    ],
)
def test_each_gap_is_named(first: str, second: str, message: str) -> None:
    (problem,) = merged(first, second).problems
    assert message in problem


def test_a_verdict_repeated_word_for_word_is_accepted() -> None:
    assert merged(FIRST, FIRST, SECOND).problems == []


def test_progress_counts_what_is_on_file_without_merging(run: Path, capsys: pytest.CaptureFixture[str]) -> None:
    (run / "fact_sheet.md").write_text(SHEET, encoding="utf-8")
    assert cli.main(["merge-verdicts", DATE, "--progress"]) == 0
    assert capsys.readouterr().out.splitlines()[0] == "no verifier has written anything"
    (run / "verification_drafts" / "V1.md").write_text(FIRST, encoding="utf-8")
    assert v.progress(DATE) == ["V1: 2 verdicts, 1 correction blocks", "1 of 3 facts have no verdict yet"]
    assert not (run / "verification.md").exists()


def test_nothing_is_written_until_the_problems_are_fixed(run: Path, capsys: pytest.CaptureFixture[str]) -> None:
    (run / "fact_sheet.md").write_text(SHEET, encoding="utf-8")
    (run / "verification_drafts" / "V1.md").write_text(FIRST, encoding="utf-8")
    assert cli.main(["merge-verdicts", DATE]) == 1
    assert "no verdict for: F-03" in capsys.readouterr().out
    assert not (run / "verification.md").exists()
    (run / "verification_drafts" / "V2.md").write_text(SECOND, encoding="utf-8")
    assert cli.main(["merge-verdicts", DATE]) == 0
    assert "- Source types: primary 3." in (run / "verification.md").read_text(encoding="utf-8")
    assert cli.main(["merge-verdicts", DATE]) == 1
    assert "--force" in capsys.readouterr().err
