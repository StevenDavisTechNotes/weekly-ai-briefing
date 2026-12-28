import pytest

from weekly_ai_briefing.harness import edition_review as r

EDITION = """## AI Technology

Scores rose to
eighty percent.[^1][^2] Costs fell by half.[^3]

| Model | Score |
|---|---|
| Opus | 80[^1] |

## Quantum Computing

Nothing moved.

[^1]: One
"""
FACTS = {"F-01", "F-02"}
STATEMENTS = """## Statements

### AI Technology
- "Scores rose to eighty": F-01
- "Costs fell by half": F-02, M-05

### Quantum Computing
- "Nothing moved": none

"""
OPEN = (
    '## Differences\n\n### 1 AI Technology\n- Edition: "Scores rose to eighty percent."\n- Record: F-01: 18\n- Fix: x\n'
)


def problems(review: str, edition: str = EDITION) -> list[str]:
    return r.review_problems(edition=edition, review=review, facts=FACTS)


def test_a_complete_comparison_passes_and_tables_need_no_statement() -> None:
    assert problems(STATEMENTS + "## Differences\n") == []


@pytest.mark.parametrize(
    ("review", "message"),
    [
        (STATEMENTS.replace('- "Nothing moved": none\n', ""), "part not compared: Quantum Computing"),
        (STATEMENTS.replace('- "Costs fell by half": F-02, M-05\n', ""), "no statement listed for: ...Costs fell by"),
        (STATEMENTS.replace('"Nothing moved"', '"Much moved"'), 'not in the edition: "Much moved"'),
        (STATEMENTS.replace("F-02, M-05", "F-09"), "unknown fact F-09"),
        (STATEMENTS + OPEN, "not settled"),
        (STATEMENTS + OPEN + "- Settled: fixed\n", "still has its wording"),
        (STATEMENTS + OPEN + "- Settled: kept:\n", "not settled"),
        (STATEMENTS + OPEN.replace("- Edition:", "- Text:"), "no '- Edition"),
    ],
)
def test_each_gap_is_named(review: str, message: str) -> None:
    found = problems(review)
    assert len(found) == 1 and message in found[0], found


def test_settled_differences_pass() -> None:
    assert problems(STATEMENTS + OPEN + "- Settled: kept: F-02 gives eighty.\n") == []
    fixed = EDITION.replace("eighty", "eighteen")
    assert problems(STATEMENTS.replace("eighty", "eighteen") + OPEN + "- Settled: fixed\n", edition=fixed) == []
