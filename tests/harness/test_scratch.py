from pathlib import Path

import pytest

from weekly_ai_briefing import __main__ as cli


def test_everything_in_the_folder_is_removed(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / "tmp" / "ResearchD3").mkdir(parents=True)
    (tmp_path / "tmp" / "ResearchD3" / "script.py").write_text("x", encoding="utf-8")
    (tmp_path / "tmp" / "note.txt").write_text("x", encoding="utf-8")
    assert cli.main(["clear-tmp"]) == 0
    assert list((tmp_path / "tmp").iterdir()) == []
    assert capsys.readouterr().out == "emptied tmp: 2 item(s)\n"


def test_a_missing_folder_is_created(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    assert cli.main(["clear-tmp"]) == 0
    assert (tmp_path / "tmp").is_dir()
