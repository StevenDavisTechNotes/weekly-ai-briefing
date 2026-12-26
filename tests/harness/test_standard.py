import pytest
from conftest import DATE, draft, fact

from weekly_ai_briefing import __main__ as cli
from weekly_ai_briefing.harness import standard as s

READS = {f"F-{n:02d}": "full document; fetched today" for n in range(1, 6)} | {"F-06": "passages only; fetched today"}
LOG = "## Five signals\n\n" + "".join(f"{n}. F-{n:02d}, why.\n" for n in range(1, 6)) + "\n## Evidence standard\n\n"
LINES = "".join(f"- F-{n:02d}: signal {n}: full document\n" for n in range(1, 6))


def test_full_reads_and_second_sources_meet_the_standard() -> None:
    second = "- F-06: M-06 revision: second source: Reuters, 2026-12-22, https://example.org/a\n"
    assert s.standard_problems(LOG + LINES + second, READS) == []


@pytest.mark.parametrize(
    ("log", "message"),
    [
        (LOG + LINES.replace("- F-03: signal 3: full document\n", ""), "signal 3: F-03 has no Evidence standard line"),
        (LOG + LINES + "- F-06: M-06 revision: full document\n", "its Read field says 'passages only'"),
        (LOG + LINES + "- F-06: M-06 revision: short: paywalled\n", "short: paywalled"),
        (LOG + LINES + "- F-06: M-06 revision: second source: Reuters\n", "no URL"),
        (LOG + LINES + "- F-09: M-06 revision: full document\n", "not a verified fact"),
        (LOG.replace("5. F-05", "5. The bill") + LINES, "4 signals"),
    ],
)
def test_each_shortfall_is_named(log: str, message: str) -> None:
    (problem,) = s.standard_problems(log, READS)
    assert message in problem


def test_the_command_reads_the_runs_files(run, capsys: pytest.CaptureFixture[str]) -> None:
    facts = [fact(f"F-{n:02d}") for n in range(1, 5)] + [fact("F-05", Read="excerpt only; cache report.md")]
    (run / "verified_facts.md").write_text(draft(*facts), encoding="utf-8")
    (run / "change_log.md").write_text(LOG + LINES, encoding="utf-8")
    assert cli.main(["check-standard", DATE]) == 1
    assert "F-05 (signal 5): its Read field says 'excerpt only'" in capsys.readouterr().out
