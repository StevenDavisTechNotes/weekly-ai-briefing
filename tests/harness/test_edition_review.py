import pytest

from weekly_ai_briefing.harness import edition_review as r

EDITION = "## AI Technology\n\nScores rose to\neighty percent.\n\n## Quantum Computing\n\nNothing moved.\n"
PARTS = "## Parts\n\n- AI Technology: 4 statements compared\n- Quantum Computing: 1 statements compared\n\n"
OPEN = (
    '## Differences\n\n### 1 AI Technology\n- Edition: "Scores rose to eighty percent."\n- Record: F-01: 18\n- Fix: x\n'
)


def test_a_complete_comparison_without_differences_passes() -> None:
    assert r.review_problems(EDITION, PARTS + "## Differences\n") == []


@pytest.mark.parametrize(
    ("review", "message"),
    [
        (PARTS.replace("- Quantum Computing: 1 statements compared\n", ""), "part not compared: Quantum Computing"),
        (PARTS + OPEN, "not settled"),
        (PARTS + OPEN + "- Settled: fixed\n", "still has its wording"),
        (PARTS + OPEN + "- Settled: kept:\n", "not settled"),
        (PARTS + OPEN.replace("- Edition:", "- Text:"), "no '- Edition"),
    ],
)
def test_each_gap_is_named(review: str, message: str) -> None:
    (problem,) = r.review_problems(EDITION, review)
    assert message in problem


def test_settled_differences_pass() -> None:
    assert r.review_problems(EDITION, PARTS + OPEN + "- Settled: kept: F-02 gives eighty.\n") == []
    fixed = EDITION.replace("eighty", "eighteen")
    assert r.review_problems(fixed, PARTS + OPEN + "- Settled: fixed\n") == []
