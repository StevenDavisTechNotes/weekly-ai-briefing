import pytest

from weekly_ai_briefing.generation import verified_facts as v

SHEET = """# Fact sheet

## Facts

### F-01 [Quantum] Old headline

- Fact: Ten developers were sued.
- Figures: 10.
- Source text:
  - "nine groups"
- Change type: level only

### F-02 [Enterprise] Noise

- Fact: Routine.
- Change type: level only

### F-03 [Economic] Last fact

- Fact: Rates rose.
- Change type: level only

## Model check

- M-01: old wording here.

## Coverage check

- Item: found F-01.
"""

VERIFICATION = """# Verification

## Verdicts

- F-01: corrected. Nine groups, not ten.
- F-02: dropped. Noise.
- F-03: unconfirmed. Could not be read.

## Fact corrections

### F-01
- Heading: [Quantum] New headline
- Fact: Nine corporate groups were sued.
- Figures: 9.

## Section corrections

### Model check
- Find: old wording here
- Replace: new wording here
"""


def test_build_applies_corrections_drops_facts_and_adds_verdicts():
    text = v.build(SHEET, VERIFICATION)
    assert "### F-01 [Quantum] New headline\n\n- Verdict: corrected\n- Fact: Nine corporate groups were sued.\n" in text
    assert '- Figures: 9.\n- Source text:\n  - "nine groups"\n- Change type: level only' in text
    assert "F-02" not in text.split("## Model check")[0]
    assert "### F-03 [Economic] Last fact\n\n- Verdict: unconfirmed\n- Fact: Rates rose." in text
    assert "- M-01: new wording here." in text
    assert "## Coverage check\n\n- Item: found F-01." in text


def test_a_dropped_last_fact_keeps_the_sheets_own_parts():
    verification = VERIFICATION.replace("F-03: unconfirmed", "F-03: dropped")
    text = v.build(SHEET, verification)
    assert "F-03" not in text.split("## Model check")[0]
    assert "## Model check" in text and "## Coverage check" in text


@pytest.mark.parametrize(
    ("old", "new", "message"),
    [
        ("- F-03: unconfirmed.", "- F-03: dropped.\n- F-09: confirmed.", "lack"),
        ("### F-01\n", "### F-03\n", "only corrected facts"),
        ("- Figures: 9.", "- Nonsense: 9.", "field 'Nonsense'"),
        ("- Find: old wording here", "- Find: absent text", "not once"),
        ("### Model check", "### Intro", "use one of"),
    ],
)
def test_corrections_that_do_not_apply_stop_the_build(old: str, new: str, message: str):
    with pytest.raises(ValueError, match=message):
        v.build(SHEET, VERIFICATION.replace(old, new))


def test_every_fact_needs_a_verdict():
    with pytest.raises(ValueError, match="F-03 has no verdict"):
        v.build(SHEET, VERIFICATION.replace("- F-03: unconfirmed. Could not be read.\n", ""))


DRAFT_READINGS = SHEET.replace("- M-01: old wording here.", "- M-01: [D1] M-01: old.")
FACT_CORRECTIONS_ONLY = VERIFICATION.partition("## Section corrections")[0]


def test_the_verifications_model_check_replaces_the_drafts_readings():
    verification = FACT_CORRECTIONS_ONLY + "## Model check\n\n- M-01: for F-01.\n"
    text = v.build(DRAFT_READINGS, verification, ["M-01"])
    assert "## Model check\n\n- M-01: for F-01.\n\n## Coverage check\n\n- Item: found F-01." in text
    assert "old." not in text


def test_the_drafts_readings_may_not_reach_the_verified_facts():
    with pytest.raises(ValueError, match="still holds"):
        v.build(DRAFT_READINGS, FACT_CORRECTIONS_ONLY, ["M-01"])
    assert "[D1]" in v.build(DRAFT_READINGS, FACT_CORRECTIONS_ONLY)


MODEL_SHEET = """## Model check

- M-01 First claim: no material evidence.
- M-02 and M-03: both read.
- State row: Fed pulse: one reading.
- W-02 Watch: no material evidence.
"""


def test_model_check_needs_one_line_per_item():
    items = ["M-01", "M-02", "M-03", "W-02", "Fed pulse"]
    v.check_model_lines(MODEL_SHEET, items)
    with pytest.raises(ValueError, match="no line for: Hiring row"):
        v.check_model_lines(MODEL_SHEET, [*items, "Hiring row"])
    with pytest.raises(ValueError, match="more than one line for: M-01"):
        v.check_model_lines(MODEL_SHEET + "- M-01 again: duplicate.\n", items)
