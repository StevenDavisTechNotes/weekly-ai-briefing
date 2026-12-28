import json
from pathlib import Path

import pytest
from test_evidence import LEGS, SHEET, VERIFICATION, entry, ledger, write

from weekly_ai_briefing.history import evidence as e
from weekly_ai_briefing.history import second_reading as s

__all__ = ["ledger"]
DATE = "2026-12-19"
MODEL = (
    "## Claims\n\n### M-01 Name\n\n- Claim: Banks decide.\n- Why we believe it: SECRET.\n- Would be wrong if: not.\n"
)


def left(number: int) -> e.LeftOut:
    return e.LeftOut(date=DATE, claim="M-01", ref=f"F-{number}", reason="topic only")


def reading(stance: str, weight: str = "") -> s.Reading:
    return s.Reading(unit=s.Unit(claim="M-01", fact=f"{DATE}/F-01"), stance=stance, weight=weight, reason="r")


def test_the_draw_mixes_left_out_facts_in_and_can_be_repeated() -> None:
    entries = [entry(DATE, f"F-{n:02d}") for n in range(1, 40)] + [entry("2026-12-26", "F-01"), entry(DATE, "E-01")]
    units = s.draw(name=DATE, entries=entries, left_out=[left(n) for n in range(50, 90)], count=30)
    assert units == s.draw(name=DATE, entries=entries, left_out=[left(n) for n in range(50, 90)], count=30)
    assert len(units) == 30
    assert sum(int(unit.fact.rpartition("-")[2]) >= 50 for unit in units) == 10
    assert all(unit.fact.startswith(f"{DATE}/F-") for unit in units)


def test_the_sheet_hides_the_first_judgment_and_the_models_evidence(ledger: Path, tmp_path: Path) -> None:
    run = tmp_path / "runs" / DATE
    run.mkdir(parents=True)
    (run / "fact_sheet.md").write_text(SHEET, encoding="utf-8")
    (run / "verification.md").write_text(VERIFICATION, encoding="utf-8")
    write(ledger, entry(DATE, "F-02", stance="contradicts", weight="strong"))
    index = e.open_index(db_path=tmp_path / "h.sqlite", folder=ledger, runs=tmp_path / "runs")
    text = s.sheet(index, units=[s.Unit(claim="M-01", fact=f"{DATE}/F-02")], model=MODEL, legs=LEGS)
    assert "Banks decide." in text and "Robots paid tolls" in text and "Two robots, not three" in text
    assert not any(word in text for word in ("SECRET", "contradicts", "strong", "Text of"))


@pytest.mark.parametrize(
    ("recorded", "second", "differ"),
    [
        (("supports", "strong"), ("contradicts", "weak"), True),
        (("supports", "strong"), ("supports", "weak"), True),
        (("supports", "strong"), ("supports", "moderate"), False),
        (("supports", "moderate"), ("none", ""), True),
        (("supports", "weak"), ("none", ""), False),
        (None, ("contradicts", "moderate"), True),
        (None, ("supports", "weak"), False),
        (None, ("none", ""), False),
    ],
)
def test_only_real_differences_are_listed(
    recorded: tuple[str, str] | None,
    second: tuple[str, str],
    differ: bool,
) -> None:
    entries = [entry(DATE, "F-01", stance=recorded[0], weight=recorded[1])] if recorded else []
    assert bool(s.disagreements(readings=[reading(*second)], entries=entries)) == differ


def test_a_reading_with_an_unknown_stance_is_refused(ledger: Path) -> None:
    (ledger / "second_readings").mkdir()
    line = {"claim": "M-01", "fact": f"{DATE}/F-01", "stance": "neutral", "weight": "weak", "reason": "r"}
    (ledger / "second_readings" / f"{DATE}.jsonl").write_text(json.dumps(line), encoding="utf-8")
    with pytest.raises(ValueError, match="line 1: stance 'neutral'"):
        s.read_readings(DATE, folder=ledger)


def test_mixed_agrees_with_entries_on_both_sides() -> None:
    both = [entry(DATE, "F-01"), entry(DATE, "F-01", leg="volumes", stance="contradicts")]
    assert s.disagreements(readings=[reading("mixed", "moderate")], entries=both) == []
    assert s.disagreements(readings=[reading("mixed", "moderate")], entries=both[:1]) != []


@pytest.mark.parametrize(("keys", "others", "expected"), [(10, 60, 10), (60, 60, 13), (60, 4, 16)])
def test_the_draw_aims_at_test_readings_and_strong_entries(keys: int, others: int, expected: int) -> None:
    strong = [entry(DATE, f"F-{n}", weight="strong") for n in range(100, 100 + keys // 2)]
    tests = [entry(DATE, f"F-{n}", leg="test") for n in range(200, 200 + keys - keys // 2)]
    plain = [entry(DATE, f"F-{n}") for n in range(300, 300 + others)]
    units = s.draw(name=DATE, entries=[*strong, *tests, *plain], left_out=[left(n) for n in range(50, 60)], count=30)
    assert sum(100 <= int(unit.fact.rpartition("-")[2]) < 300 for unit in units) == expected
