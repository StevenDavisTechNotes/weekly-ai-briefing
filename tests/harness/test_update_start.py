from pathlib import Path

import pytest
from conftest import DATE

from weekly_ai_briefing import __main__ as cli

MODEL = """As of: 2026-11-21

## Claims

### M-01 First claim

- Why we believe it:
  - The harness moves scores:
    - In the week to 2026-11-20:
      - New result (F-03).
        - Deeper detail.
      - Second result (2026-11-14/F-09).
    - In the week to 2026-11-13: one more thing.
  - Against the claim:
    - COUNTER.

## Watching

- W-01 Something (F-04). In the week to 2026-11-20 nothing came.
"""
DATED = """As of: 2026-11-21

## Claims

### M-01 First claim

- Why we believe it:
  - The harness moves scores:
    - New result (2026-11-21/F-03).
      - Deeper detail.
    - Second result (2026-11-14/F-09).
    - One more thing.
  - Against the claim:
    - COUNTER.

## Watching

- W-01 Something (2026-11-21/F-04). In the week to 2026-11-20 nothing came.
"""
TABLE = "As of: 2026-11-21\n\n| Row | Source |\n|---|---|\n| Memory prices | F-07 |\n"
BACKGROUND = "## B-01 Story\n\n- F-01.\n"


@pytest.fixture
def state(run: Path) -> Path:
    folder = run.parent.parent
    for name, text in (("current_model", MODEL), ("state_table", TABLE), ("background", BACKGROUND)):
        (folder / f"{name}.md").write_text(text, encoding="utf-8")
    return folder


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_last_weeks_evidence_is_dated_and_the_originals_are_saved(run: Path, state: Path) -> None:
    assert cli.main(["start-update", DATE]) == 0
    assert read(state / "current_model.md") == DATED
    assert "| 2026-11-21/F-07 |" in read(state / "state_table.md")
    assert read(state / "background.md") == BACKGROUND
    assert read(run / "current_model_before.md") == MODEL
    assert read(run / "state_table_before.md") == TABLE
    assert read(run / "background_before.md") == BACKGROUND
    assert cli.main(["start-update", DATE]) == 0
    assert read(state / "current_model.md") == DATED


def test_a_revised_file_is_kept_unless_forced(state: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert cli.main(["start-update", DATE]) == 0
    (state / "current_model.md").write_text(DATED + "Revised.\n", encoding="utf-8")
    assert cli.main(["start-update", DATE]) == 1
    assert "already revised" in capsys.readouterr().err
    assert read(state / "current_model.md") == DATED + "Revised.\n"
    assert cli.main(["start-update", DATE, "--force"]) == 0
    assert read(state / "current_model.md") == DATED


def test_an_emptied_model_stops_it_before_anything_is_written(
    run: Path,
    state: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    (state / "current_model.md").write_text("", encoding="utf-8")
    assert cli.main(["start-update", DATE]) == 1
    assert "has no claims" in capsys.readouterr().err
    assert read(state / "state_table.md") == TABLE
    assert list(run.glob("*_before.md")) == []
