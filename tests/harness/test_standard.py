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


@pytest.mark.parametrize(
    ("label", "source_type", "fails"),
    [
        ("Ohio law makes data centers pay", "secondhand", True),
        ("A wave of state rules", "wire or trade", True),
        ("Ohio law makes data centers pay", "primary", False),
        ("A firm reports an outage", "secondhand", False),
    ],
)
def test_a_retelling_of_a_law_read_in_full_does_not_meet_the_standard(
    run,
    capsys: pytest.CaptureFixture[str],
    label: str,
    source_type: str,
    fails: bool,
) -> None:
    facts = [fact(f"F-{n:02d}") for n in range(1, 5)]
    facts.append(fact("F-05", Source_type=source_type).replace("Label of F-05", label))
    (run / "verified_facts.md").write_text(draft(*facts), encoding="utf-8")
    (run / "change_log.md").write_text(LOG + LINES, encoding="utf-8")
    assert cli.main(["check-standard", DATE]) == int(fails)
    assert ("source type is not primary" in capsys.readouterr().out) == fails

    second = LINES.replace("signal 5: full document", "signal 5: second source: Reuters, https://example.org/b")
    (run / "change_log.md").write_text(LOG + second, encoding="utf-8")
    assert cli.main(["check-standard", DATE]) == 0


def changes(*bullets: str) -> str:
    return "\n## Model changes\n\n" + "".join(f"- {bullet}\n" for bullet in bullets)


def revision(number: int, status: str = "revised", cites: str = "F-01") -> str:
    return f"M-0{number} Name: {status}. Because of {cites}."


def test_more_than_two_revisions_need_a_met_test() -> None:
    two = [revision(1), revision(2), revision(4, status="holds", cites="F-99")]
    assert s.standard_problems(LOG + LINES + changes(*two), READS) == []
    (problem,) = s.standard_problems(LOG + LINES + changes(*two, revision(3)), READS)
    assert "3 claims revised" in problem and "M-01, M-02, M-03" in problem
    assert s.standard_problems(LOG + LINES + changes(*two, revision(3, status="revised, test met")), READS) == []


def test_every_fact_cited_for_a_change_is_listed_but_another_editions_is_not() -> None:
    cited = "F-01, F-06 and 2026-12-19/F-07"
    (problem,) = s.standard_problems(LOG + LINES + changes(revision(1, cites=cited)), READS)
    assert problem == "M-01: cited but not under Evidence standard: F-06"
    (problem,) = s.standard_problems(LOG + LINES + changes("New claim M-09 Name: it qualifies, F-06."), READS)[:1]
    assert problem == "M-09: cited but not under Evidence standard: F-06"


def test_context_needs_a_reason_and_carries_nothing() -> None:
    context = "- F-06: M-01 revision: context: background only\n"
    assert s.standard_problems(LOG + LINES + context + changes(revision(1, cites="F-01, F-06")), READS) == []
    (problem,) = s.standard_problems(LOG + LINES + "- F-06: M-01 revision: context\n", READS)
    assert problem == "F-06 (M-01 revision): context needs a reason"
    (problem,) = s.standard_problems(LOG + LINES + context + changes(revision(1, cites="F-06")), READS)
    assert problem == "M-01: no fact under Evidence standard carries the change"
    swapped = LINES.replace("F-03: signal 3: full document", "F-03: signal 3: context: aside")
    (problem,) = s.standard_problems(LOG + swapped, READS)
    assert problem == "signal 3: F-03 has no Evidence standard line"


def test_thin_reads_lists_likely_signals_until_a_second_source_is_found(run) -> None:
    facts = [
        fact("F-01", Bears_on="M-01 (test)", Read="passages only; cache report.md"),
        fact("F-02", Change_type="acceleration: faster", Read="excerpt only; cache report.md"),
        fact("F-03", Read="passages only; cache report.md"),
        fact("F-04", Bears_on="M-01 (test)"),
    ]
    (run / "verified_facts.md").write_text(draft(*facts), encoding="utf-8")
    assert [line.split(" ")[0] for line in s.thin_facts(DATE)] == ["F-01", "F-02"]
    assert s.thin_facts(DATE)[0].endswith(": passages only; reads a claim's test")
    (run / "verification.md").write_text(
        "## Verdicts\n\n- F-01: confirmed. Re-read.\n  Second source: Reuters, 12-20, https://example.org/r\n",
        encoding="utf-8",
    )
    (run / "second_sources.md").write_text("- F-02: none found: three searches\n", encoding="utf-8")
    assert s.thin_facts(DATE) == []
