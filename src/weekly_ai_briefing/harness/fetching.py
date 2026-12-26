"""Saves the full text of a web page or PDF to the source cache, so that a session reads it from a file.

Research saves to source_document_cache/<date>/. Verification saves its own live copies in the `verification` folder
inside it, so that they never pass for the copy research read.

Run it as `uv run weekly-ai-briefing fetch <date> <url> [--verification]`.
"""

import datetime
import io
import logging
import re
import warnings
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

import httpx2
from markitdown import MarkItDown, MarkItDownException, StreamInfo

from weekly_ai_briefing.generation.source_cache import cache_folder, copies_of, file_stem

TIMEOUT_SECONDS = 60
SHORTEST_PAGE = 400  # characters; less is a cookie notice or an empty script-built page
BROWSER = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Safari/537.36"
SEC_AGENT = "weekly-ai-briefing research script"  # sec.gov refuses a browser's name from a script
READ_ANOTHER_WAY = "read the URL with your web tool and save the text by hand"
DATA_IMAGE = re.compile(r"!\[[^\]]*\]\(data:[^)]*\)")


@dataclass(frozen=True)
class Page:
    content: bytes
    media_type: str
    charset: str | None


def download(url: str) -> Page:
    agent = SEC_AGENT if "sec.gov/" in url else BROWSER
    try:
        response = httpx2.get(
            url,
            headers={"User-Agent": agent, "Accept-Language": "en-US,en"},
            follow_redirects=True,
            timeout=TIMEOUT_SECONDS,
        )
    except httpx2.HTTPError as error:
        raise RuntimeError(f"{url}: {error or type(error).__name__}; {READ_ANOTHER_WAY}") from error
    if response.status_code != httpx2.codes.OK:
        raise RuntimeError(f"{url}: HTTP {response.status_code}; {READ_ANOTHER_WAY}")
    return Page(
        content=response.content,
        media_type=response.headers.get("content-type", "").split(";")[0].strip().lower(),
        charset=response.charset_encoding,
    )


def page_text(page: Page) -> str:
    """The page as markdown, without embedded images."""
    charset = page.charset or "utf-8"
    if page.media_type == "text/plain" or page.media_type.endswith("json"):
        return page.content.decode(charset, errors="replace").strip()
    if page.media_type == "application/pdf" or page.content.startswith(b"%PDF-"):
        info = StreamInfo(extension=".pdf")
    else:
        info = StreamInfo(extension=".html", charset=charset)
    # The converters warn about fonts and markup that do not affect the text.
    logging.getLogger("pdfminer").setLevel(logging.ERROR)
    with warnings.catch_warnings(action="ignore"):
        text = MarkItDown().convert_stream(io.BytesIO(page.content), stream_info=info).text_content
    return re.sub(r"\n{3,}", "\n\n", DATA_IMAGE.sub("", text)).strip()


def target_folder(date: str, verification: bool) -> Path:
    return cache_folder(date) / "verification" if verification else cache_folder(date)


def fetch(date: str, url: str, verification: bool = False, get: Callable[[str], Page] = download) -> str:
    """Saves the page unless the folder has it, and says in one line which file holds it."""
    folder = target_folder(date=date, verification=verification)
    if copies := copies_of(url=url, folder=folder):
        return f"already saved: {copies[0].as_posix()}"
    try:
        text = page_text(get(url))
    except MarkItDownException as error:
        raise RuntimeError(f"{url}: could not be converted to text; {READ_ANOTHER_WAY}") from error
    if len(text) < SHORTEST_PAGE:
        raise RuntimeError(f"{url}: only {len(text)} characters of text; {READ_ANOTHER_WAY}")
    fetched = datetime.datetime.now().astimezone().isoformat(timespec="minutes")
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{file_stem(url)}.md"
    path.write_text(f"URL: {url}\nFetched: {fetched}\n\n{text}\n", encoding="utf-8")
    return f"saved: {path.as_posix()} ({len(text):,} characters, {text.count('\n') + 1:,} lines; fetched {fetched})"
