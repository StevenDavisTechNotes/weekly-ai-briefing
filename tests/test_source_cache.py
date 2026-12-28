import base64
from pathlib import Path

import pytest
from anthropic.types import (
    Base64PDFSource,
    DocumentBlock,
    PlainTextSource,
    TextBlock,
    WebFetchBlock,
    WebFetchToolResultBlock,
    WebFetchToolResultErrorBlock,
)

from weekly_ai_briefing.generation import source_cache as c

# cspell:ignore bankofengland pdfs

DATE = "2026-11-28"


@pytest.fixture
def cache(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    folder = tmp_path / "source_document_cache"
    monkeypatch.setattr(c, "SOURCE_CACHE_FOLDER", folder)
    return folder


def fetched(url: str, source: PlainTextSource | Base64PDFSource) -> WebFetchToolResultBlock:
    return WebFetchToolResultBlock(
        type="web_fetch_tool_result",
        tool_use_id="t1",
        content=WebFetchBlock(
            type="web_fetch_result",
            url=url,
            retrieved_at="2026-11-24T10:00:00Z",
            content=DocumentBlock(type="document", source=source),
        ),
    )


def test_file_stem_is_readable_and_unique():
    stem = c.file_stem("https://www.bankofengland.co.uk/financial-stability-report/2026/november-2026")
    assert stem.startswith("bankofengland-co-uk-financial-stability-report-2026-november-2026-")
    assert stem != c.file_stem("https://www.bankofengland.co.uk/financial-stability-report/2026/may-2026")


def test_save_fetch_results_keeps_text_and_pdfs_and_skips_the_rest(cache: Path):
    text = PlainTextSource(type="text", media_type="text/plain", data="Page text.")
    pdf = Base64PDFSource(type="base64", media_type="application/pdf", data=base64.b64encode(b"%PDF-1").decode())
    error = WebFetchToolResultBlock(
        type="web_fetch_tool_result",
        tool_use_id="t2",
        content=WebFetchToolResultErrorBlock(type="web_fetch_tool_result_error", error_code="url_not_accessible"),
    )
    saved = c.save_fetch_results(
        DATE,
        [
            TextBlock(type="text", text="hi"),
            fetched("https://example.com/a", text),
            fetched("https://example.com/b.pdf", pdf),
            error,
        ],
    )
    assert [path.suffix for path in saved] == [".md", ".pdf"]
    assert saved[0].read_text(encoding="utf-8") == (
        "URL: https://example.com/a\nFetched: 2026-11-24T10:00:00Z\n\nPage text."
    )
    assert saved[1].read_bytes() == b"%PDF-1"
    assert saved[0].parent == cache / DATE


def test_prune_keeps_the_newest_dates_and_other_files(cache: Path):
    for name in ("2026-11-14", "2026-11-21", "2026-11-28", "notes"):
        (cache / name).mkdir(parents=True)
    removed = c.prune(keep=2)
    assert [path.name for path in removed] == ["2026-11-14"]
    assert sorted(path.name for path in cache.iterdir()) == ["2026-11-21", "2026-11-28", "notes"]


def test_prune_without_a_cache_does_nothing(cache: Path):
    assert c.prune() == []


def write_cache_file(cache: Path, name: str, url: str | None) -> None:
    folder = cache / DATE
    folder.mkdir(parents=True, exist_ok=True)
    (folder / name).write_text((f"URL: {url}\nFetched: t\n\n" if url else "") + "text", encoding="utf-8")


def test_check_reports_invalid_read_missing_files_and_duplicate_urls(cache: Path, tmp_path: Path):
    write_cache_file(cache, "a.md", "https://x.com/p")
    write_cache_file(cache, "b.md", "https://X.com/p/")
    write_cache_file(cache, "c.md", None)
    sheet = tmp_path / "fact_sheet.md"
    sheet.write_text(
        "### F-01 [Quantum] ok\n\n- Read: full document; fetched t; cache a.md\n- Change type: level only\n\n"
        "### F-02 [Quantum] no file\n\n- Read: full document; fetched t\n\n"
        "### F-03 [Quantum] missing\n\n- Read: passages only; fetched t; cache missing.md\n\n"
        "### F-04 [Quantum] bad status\n\n- Read: read it all\n\n"
        "### F-05 [Quantum] automatic\n\n- Read: full document; fetched t; cache automatic\n",
        encoding="utf-8",
    )
    assert c.check(DATE, sheet) == [
        "F-02: Read names no cache file",
        "F-03: cache file missing.md not found",
        "F-04: Read must begin with full document, passages only, excerpt only or not read",
        'c.md: first line must be "URL: <url>"',
        "a.md, b.md: same URL; keep one file per source",
    ]


def test_a_draft_is_checked_only_against_the_files_it_names(cache: Path, tmp_path: Path):
    write_cache_file(cache, "a.md", "https://x.com/p")
    write_cache_file(cache, "another-workers.md", None)
    sheet = tmp_path / "D1.md"
    sheet.write_text("### D1-01 [Quantum] ok\n\n- Read: full document; fetched t; cache a.md\n", encoding="utf-8")
    assert c.check(DATE, sheet) == []
    sheet.write_text("### D1-01 [Quantum] ok\n\n- Read: full document; fetched t; cache b.md\n", encoding="utf-8")
    assert c.check(DATE, sheet) == ["D1-01: cache file b.md not found"]


def test_check_is_clean_for_one_file_per_source(cache: Path, tmp_path: Path):
    write_cache_file(cache, "a.md", "https://x.com/p")
    sheet = tmp_path / "fact_sheet.md"
    sheet.write_text("### F-01 [Quantum] ok\n\n- Read: full document; fetched t; cache a.md\n", encoding="utf-8")
    assert c.check(DATE, sheet) == []
