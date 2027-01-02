from pathlib import Path

import pytest

from weekly_ai_briefing import __main__ as cli
from weekly_ai_briefing.edition import previous

BOTTOM_MATTER = (
    "---\n"
    'title: "T"\n'
    "publication_date: 2026-11-21\n"
    "survey_begin_date: 2026-11-14\n"
    "survey_last_date: 2026-11-20\n"
    'summary: "S"\n'
    "---\n"
)


@pytest.fixture
def editions(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    monkeypatch.setattr(previous, "MARKDOWN_FOLDER", tmp_path)
    earlier = f"## Orientation: Signals\n\nLast week's signals.\n\n## AI Technology\n\nBody text.\n\n{BOTTOM_MATTER}"
    (tmp_path / "2026-11-21-claude.md").write_text(earlier, encoding="utf-8")
    (tmp_path / "2026-11-28-claude.md").write_text("## Orientation: This week\n", encoding="utf-8")
    return tmp_path


def test_only_the_orientation_and_metadata_are_printed(editions: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert cli.main(["previous-edition", "2026-11-28"]) == 0
    text = capsys.readouterr().out
    assert "Last week's signals." in text and "title:" in text
    assert "Body text." not in text and "This week" not in text


def test_without_an_earlier_edition_it_says_so(editions: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert cli.main(["previous-edition", "2026-11-21"]) == 0
    assert capsys.readouterr().out == "No earlier edition.\n"
