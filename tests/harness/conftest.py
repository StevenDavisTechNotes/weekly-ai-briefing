"""A small run folder: a model with two claims, one row and one watching item, and drafts that fit it."""

from collections.abc import Callable
from pathlib import Path

import pytest

DATE = "2026-11-28"
URL = "https://example.org/report"
MODEL = """## Claims

### M-01 First claim

- Dimensions: AI Technology (evaluation); Enterprise AI Adoption (validation).

### M-02 Second claim

- Dimensions: Economic Structural Change (rates; not AI Technology).

## Watching

- W-01 Something new. Lane: fast.
"""
TABLE = """## Row definitions

### Memory prices

- Why it is in the table: M-02.
"""


def fact(id: str, tag: str = "AI Technology", **changes: str) -> str:
    """A well-formed fact block; `changes` replaces fields, with _ for a space in the name."""
    fields = {
        "Fact": "Output rose to 1,250 units.",
        "Figures": "1,250 units",
        "Source text": '"Output rose to 1,250 units in November."',
        "Source": f"Example, 2026-11-25, {URL}",
        "Source type": "primary",
        "Read": "full document; fetched 2026-11-26; cache report.md",
        "Bears on": "M-01",
        "Change type": "level only",
        "Expected vs. happened": "as expected",
        "Consequence": "none",
        "Inference": "none",
    } | {name.replace("_", " "): value for name, value in changes.items()}
    return f"### {id} [{tag}] Label of {id}\n\n" + "".join(f"- {name}: {value}\n" for name, value in fields.items())


def draft(*facts: str, checks: str = "- M-01: no material evidence.", limits: str = "- None.") -> str:
    blocks = "\n".join(facts)
    return f"## Facts\n\n{blocks}\n## Model check\n\n{checks}\n\n## Research limits\n\n{limits}\n"


@pytest.fixture
def run(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """The run folder of DATE in a scratch repository, which becomes the current folder."""
    monkeypatch.chdir(tmp_path)
    folder = tmp_path / "state" / "runs" / DATE
    (folder / "research_drafts").mkdir(parents=True)
    (folder / "verification_drafts").mkdir()
    (tmp_path / "state" / "current_model.md").write_text(MODEL, encoding="utf-8")
    (tmp_path / "state" / "state_table.md").write_text(TABLE, encoding="utf-8")
    cache = tmp_path / "source_document_cache" / DATE
    cache.mkdir(parents=True)
    (cache / "report.md").write_text(
        f"URL: {URL}\nFetched: today\n\nOutput rose to 1,250 units in November.\n",
        encoding="utf-8",
    )
    return folder


@pytest.fixture
def seven_drafts(run: Path) -> Callable[..., Path]:
    """Writes D1 to D7, one fact each, with D<n>=text replacing a draft."""

    def write(**replaced: str) -> Path:
        checks = "- M-01: read.\n- **M-02 Second claim:** read.\n- W-01: nothing.\n"
        checks += '- State row "Memory prices": up.'
        for number in range(1, 8):
            text = replaced.get(f"D{number}") or draft(fact(f"D{number}-01"), checks=checks)
            (run / "research_drafts" / f"D{number}.md").write_text(text, encoding="utf-8")
        return run / "research_drafts"

    return write
