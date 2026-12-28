from pathlib import Path

import pytest
from conftest import DATE, URL

from weekly_ai_briefing import __main__ as cli
from weekly_ai_briefing.generation import source_cache
from weekly_ai_briefing.harness import fetching as f

BODY = "<p>Long enough. " + "word " * 100 + "</p>"


def html(url: str) -> f.Page:
    return f.Page(content=f"<html><body>{BODY}</body></html>".encode(), media_type="text/html", charset=None)


def not_expected(url: str) -> f.Page:
    raise AssertionError(f"{url} was downloaded again")


def test_a_page_is_saved_in_the_cache_format(run: Path) -> None:
    message = f.fetch(date=DATE, url="https://example.org/new", get=html)
    (path,) = source_cache.copies_of(url="https://example.org/new/", folder=source_cache.cache_folder(DATE))
    assert path.as_posix() in message and message.startswith("saved: ")
    lines = path.read_text(encoding="utf-8").splitlines()
    assert lines[0] == "URL: https://example.org/new" and lines[1].startswith("Fetched: ") and lines[2] == ""
    assert lines[3].startswith("Long enough.")


def test_a_saved_page_is_not_downloaded_again(run: Path) -> None:
    assert f.fetch(date=DATE, url=URL, get=not_expected).endswith("report.md")


def test_the_command_run_inside_the_cache_uses_the_repository_cache(
    run: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    root = Path.cwd()
    monkeypatch.setattr(cli, "REPO_ROOT", root)
    monkeypatch.chdir(source_cache.cache_folder(DATE).resolve())
    assert cli.main(["fetch", DATE, URL]) == 0
    assert capsys.readouterr().out.startswith("already saved: ")
    assert not (root / "source_document_cache" / DATE / "source_document_cache").exists()


def test_verification_gets_its_own_copy_and_the_research_cache_stays_valid(run: Path) -> None:
    f.fetch(date=DATE, url=URL, verification=True, get=html)
    assert len(list((source_cache.cache_folder(DATE) / "verification").glob("*.md"))) == 1
    (run / "fact_sheet.md").write_text("", encoding="utf-8")
    assert source_cache.check(DATE) == []


def test_a_nearly_empty_page_is_refused_and_not_saved(run: Path) -> None:
    def notice(url: str) -> f.Page:
        return f.Page(content=b"<p>Enable JavaScript</p>", media_type="text/html", charset="utf-8")

    with pytest.raises(RuntimeError, match="only 17 characters"):
        f.fetch(date=DATE, url="https://example.org/empty", get=notice)
    assert [path.name for path in source_cache.cache_folder(DATE).iterdir()] == ["report.md"]


def test_plain_text_is_kept_as_it_is() -> None:
    page = f.Page(content="a < b\n\u00e9".encode("latin-1"), media_type="text/plain", charset="latin-1")
    assert f.page_text(page) == "a < b\n\u00e9"
