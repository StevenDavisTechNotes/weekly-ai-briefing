from pathlib import Path

import pytest

from weekly_ai_briefing.generation import run_metrics as r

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
    r.record_usage(DATE, "A", minutes=10, tokens=1000, requests=7)
    r.record_usage(DATE, "A", minutes=2.5, tokens=500, requests=1)
    assert r.load_usage(DATE) == {"A": {"minutes": 12.5, "tokens": 1500, "requests": 8}}
    text = r.write_metrics(DATE).read_text(encoding="utf-8")
    assert "- Verdicts: confirmed 1, corrected 1, " not in text
    assert "- Verdicts: confirmed 1, corrected 1." in text
    assert "| A | 12 | 1,500 | 8 |  |" in text


def test_usage_records_each_model_once(run: Path):
    r.record_usage(DATE, "B", minutes=1, model="m-one")
    r.record_usage(DATE, "B", minutes=1, model="m-one")
    r.record_usage(DATE, "B", minutes=1, model="m-two")
    assert r.load_usage(DATE)["B"] == {"minutes": 3, "model": "m-one, m-two", "tokens": None}
    assert "| B | 3 |  |  | m-one, m-two |" in r.write_metrics(DATE).read_text(encoding="utf-8")


def test_history_has_a_line_per_run(run: Path):
    assert f"| {DATE} | 2 | 1 | 1 | 0 | 0 |  | 0 |" in r.history()


def test_missing_or_zero_tokens_are_null_and_blank(run: Path):
    r.record_usage(DATE, "C", minutes=1, tokens=0)
    assert r.load_usage(DATE)["C"]["tokens"] is None
    r.record_usage(DATE, "C", minutes=1, tokens=300)
    assert r.load_usage(DATE)["C"]["tokens"] == 300
    assert "| C | 2 | 300 |  |  |" in r.write_metrics(DATE).read_text(encoding="utf-8")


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
