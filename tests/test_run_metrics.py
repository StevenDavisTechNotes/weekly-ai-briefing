from pathlib import Path

import pytest

from weekly_ai_briefing import __main__ as cli
from weekly_ai_briefing.config import PHASE_MODELS
from weekly_ai_briefing.generation import run_metrics as r
from weekly_ai_briefing.generation import search_counts

DATE = "2026-11-28"
FACT_SHEET = """# Fact sheet

## Facts

### F-01 [Financial Services] One

- Source type: primary.
- Read: full document.
- Change type: reversal.

### F-02 [Quantum] Two

- Source type: secondhand (digest).
- Read: excerpt only; paywalled.
- Change type: level only.
"""
VERIFICATION = """# Verification

## Verdicts

- F-01: confirmed. Re-read.
- F-02: corrected. Date was wrong.

## Flags

- F-02: the label is wrong.
"""


@pytest.fixture
def run(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    monkeypatch.setattr(r, "STATE_FOLDER", tmp_path / "state")
    monkeypatch.setattr(r, "MARKDOWN_FOLDER", tmp_path / "editions")
    monkeypatch.setattr(search_counts, "OMP_SESSION_FOLDER", tmp_path / "sessions")
    folder = tmp_path / "state" / "runs" / DATE
    folder.mkdir(parents=True)
    (folder / "fact_sheet.md").write_text(FACT_SHEET, encoding="utf-8")
    (folder / "verification.md").write_text(VERIFICATION, encoding="utf-8")
    return folder


def test_metrics_count_the_run_files(run: Path):
    m = r.metrics(DATE)
    assert m["facts"] == 2 and m["full_reads"] == 1
    assert m["dimensions"] == {"Financial Services": 1, "Quantum": 1}
    assert m["verdicts"] == {"confirmed": 1, "corrected": 1}
    assert m["source_types"] == {"primary": 1, "secondhand": 1}
    assert m["change_types"] == {"reversal": 1, "level only": 1}
    assert m["spoken_words"] is None


def test_usage_adds_up_and_lands_in_the_metrics_file(run: Path):
    r.record_usage(DATE, "A", minutes=10)
    r.record_usage(DATE, "A", minutes=2.5)
    assert r.load_usage(DATE) == {"A": {"minutes": 12.5, "model": ":".join(PHASE_MODELS["A"])}}
    text = r.write_metrics(DATE).read_text(encoding="utf-8")
    assert "- Verdicts: confirmed 1, corrected 1, " not in text
    assert "- Verdicts: confirmed 1, corrected 1." in text
    assert f"| A | 12 | {':'.join(PHASE_MODELS['A'])} |" in text


def test_usage_records_the_phases_configured_model(run: Path):
    r.record_usage(DATE, "C", minutes=1)
    assert r.load_usage(DATE)["C"] == {"minutes": 1, "model": "claude-opus-5-6:high"}
    assert "| C | 1 | claude-opus-5-6:high |" in r.write_metrics(DATE).read_text(encoding="utf-8")


def test_only_a_harness_run_records_the_helper_models(run: Path, capsys: pytest.CaptureFixture[str]):
    r.record_usage(DATE, "B", minutes=1)
    assert r.load_usage(DATE)["B"]["model"] == ":".join(PHASE_MODELS["B"])
    assert cli.main(["metrics", DATE, "--phase", "B", "--minutes", "1"]) == 0
    assert r.load_usage(DATE)["B"]["model"] == "claude-opus-5-6:high, claude-sonnet-5-6:high B verifiers"


def test_history_has_a_line_per_run(run: Path):
    assert f"| {DATE} | 2 | 1 | 1 | 0 | 0 |  | 0 |" in r.history()


def test_source_types_read_types_sites_and_coverage_are_counted_over_the_whole_sheet(run: Path):
    def fact(n: int, source_type: str, read: str, url: str) -> str:
        return (
            f"### F-{n:02d} [Quantum] Fact\n\n- Source: Outlet, title, {url}\n- Source type: {source_type}\n"
            f"- Read: {read}\n- Change type: level only\n\n"
        )

    types = ["wire", "trade (press)", "wire or trade", "primary (preprint)"] + ["primary"] * 6
    reads = ["full document; a"] * 3 + ["passages only; b"] * 2 + ["excerpt only"] + ["full text via reader"] * 4
    urls = ["https://www.cnbc.com/a"] * 2 + [f"https://site{n}.com/a" for n in range(8)]
    sheet = "# Fact sheet\n\n## Facts\n\n" + "".join(fact(n + 1, *row) for n, row in enumerate(zip(types, reads, urls)))
    sheet += (
        "## Coverage check\n\n- A deal: found F-01\n- A bill: added F-11\n"
        "- A rumour: unconfirmed, searched Reuters\n- Note: nothing\n\n## Research limits\n\n- A: found\n"
    )
    (run / "fact_sheet.md").write_text(sheet, encoding="utf-8")
    text = r.format_metrics(DATE, r.metrics(DATE))
    assert "- Source types: primary 7, wire or trade 3." in text
    assert "- Read: full document 3, passages only 2, excerpt only 1, other 4." in text
    assert "- Sources over a tenth of the facts: cnbc.com 2." in text
    assert "- Coverage check: found 1, added 1, unconfirmed 1." in text
    counts = r.sheet_counts(DATE).splitlines()
    assert len(counts) == 5 and counts[0] == "- Change types: level only 10." and all(line in text for line in counts)


def test_facts_are_counted_as_corrected_once_verified_facts_exists(run: Path):
    (run / "verified_facts.md").write_text(FACT_SHEET.split("### F-02")[0], encoding="utf-8")
    (run / "verification.md").write_text(
        VERIFICATION + "\n## Fact corrections\n\n### F-01\n- Read: passages only\n\n### F-02\n- Figures: 2\n",
        encoding="utf-8",
    )
    text = r.format_metrics(DATE, r.metrics(DATE))
    assert "- Facts: 2 found, 1 kept, of which 1 read in full." in text
    assert "- By dimension: Financial Services 1." in text
    assert "- Source types: primary 1." in text
    assert "- Corrected only in Read or Source type: 1 of 2." in text
