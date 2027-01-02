from pathlib import Path

from conftest import DATE, TABLE

from weekly_ai_briefing import __main__ as cli

MODEL = """## Claims

### M-01 First claim

- Claim: Scores depend on the harness.
- Dimensions: AI Technology.
- Why we believe it:
  - The harness moves scores:
    - OLD evidence bullet.
    - In the week to 2026-11-20:
      - OLD week.
    - In the week to 2026-11-27:
      - NEW week.
  - Against the claim:
    - COUNTER evidence.
- Would be wrong if: TEST ONE.

### M-02 Second claim

- Claim: Rates rise.
- Dimensions: Economic Structural Change.
- Why we believe it:
  - SECRET of the other claim.
- Would be wrong if: TEST TWO.

## Watching

- W-01 Something new.
"""


def test_the_verification_pack_has_the_tests_and_no_evidence(run: Path) -> None:
    (run.parent.parent / "current_model.md").write_text(MODEL, encoding="utf-8")
    table = "| Row | Direction |\n|---|---|\n| Memory prices | up |\n\n" + TABLE
    (run.parent.parent / "state_table.md").write_text(table, encoding="utf-8")
    assert cli.main(["state-pack", DATE, "B"]) == 0
    text = (run / "verification_drafts" / "state.md").read_text(encoding="utf-8")
    for kept in ("TEST ONE", "TEST TWO", "W-01 Something new", "| Memory prices | up |", "Why it is in the table"):
        assert kept in text
    for left in ("OLD evidence", "NEW week", "SECRET"):
        assert left not in text


def test_a_pack_keeps_the_tests_latest_week_and_counter_evidence(run: Path) -> None:
    (run.parent.parent / "current_model.md").write_text(MODEL, encoding="utf-8")
    table = "| Row | Direction |\n|---|---|\n| Memory prices | up |\n\n" + TABLE
    (run.parent.parent / "state_table.md").write_text(table, encoding="utf-8")
    (run.parent.parent / "background.md").write_text(
        "## B-01 Harness story\n\n- Underlies: M-01.\n- Milestones:\n\n## B-02 Rates story\n\n- Underlies: M-02.\n",
        encoding="utf-8",
    )
    assert cli.main(["state-pack", DATE, "1"]) == 0
    text = (run / "research_drafts" / "state_D1.md").read_text(encoding="utf-8")
    for kept in ("TEST ONE", "The harness moves scores", "NEW week", "COUNTER evidence", "Rates rise", "TEST TWO"):
        assert kept in text
    for kept in ("W-01 Something new", "| Memory prices | up |", "Harness story"):
        assert kept in text
    for left in ("OLD evidence", "OLD week", "SECRET", "Rates story", "Why it is in the table"):
        assert left not in text
