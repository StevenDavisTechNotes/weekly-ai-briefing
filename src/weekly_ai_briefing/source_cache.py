"""Short-lived copies of the sources phase A reads, in source_document_cache/<date>/, which git ignores.

Verification reads a copy only to explain a difference between a fact and its live source. Publishing deletes all
but the newest SOURCE_CACHE_KEEP date folders.

usage:
    uv run python -m weekly_ai_briefing.source_cache --prune
    uv run python -m weekly_ai_briefing.source_cache --check 2026-11-28
"""

import argparse
import base64
import hashlib
import re
import shutil
from collections.abc import Iterable, Sequence
from pathlib import Path
from typing import Any

from weekly_ai_briefing.config import SOURCE_CACHE_FOLDER, SOURCE_CACHE_KEEP, STATE_FOLDER

DATE_FOLDER = re.compile(r"\d{4}-\d{2}-\d{2}")
READ_STATUSES = ("full document", "passages only", "excerpt only", "not read")
CACHE_NAME = re.compile(r"[A-Za-z0-9][\w.\-]*\.(?:md|pdf)\b")


def cache_folder(date: str) -> Path:
    return SOURCE_CACHE_FOLDER / date


def file_stem(url: str) -> str:
    """A readable, unique file name for a URL: its host and path as a slug, plus a short hash."""
    slug = re.sub(r"[^A-Za-z0-9]+", "-", re.sub(r"^https?://(www\.)?", "", url)).strip("-")[:80]
    return f"{slug}-{hashlib.sha256(url.encode()).hexdigest()[:8]}"


def save_fetch_results(date: str, content: Iterable[Any]) -> list[Path]:
    """Saves the page text, or PDF, of each successful web_fetch result among a response's content blocks."""
    saved = []
    for block in content:
        if getattr(block, "type", None) != "web_fetch_tool_result":
            continue
        result = block.content
        if getattr(result, "type", None) != "web_fetch_result":
            continue  # a fetch error; nothing was read
        source = result.content.source
        folder = cache_folder(date)
        folder.mkdir(parents=True, exist_ok=True)
        stem = file_stem(result.url)
        if source.type == "base64":
            path = folder / f"{stem}.pdf"
            path.write_bytes(base64.b64decode(source.data))
        else:
            path = folder / f"{stem}.md"
            header = f"URL: {result.url}\nFetched: {result.retrieved_at or 'unknown'}\n\n"
            path.write_text(header + source.data, encoding="utf-8")
        saved.append(path)
    return saved


def prune(keep: int = SOURCE_CACHE_KEEP) -> list[Path]:
    """Deletes every date folder but the newest `keep`; anything else in the cache folder is left alone."""
    if not SOURCE_CACHE_FOLDER.is_dir():
        return []
    dated = sorted(path for path in SOURCE_CACHE_FOLDER.iterdir()
                   if path.is_dir() and DATE_FOLDER.fullmatch(path.name))
    doomed = dated[:-keep] if keep > 0 else dated
    for path in doomed:
        shutil.rmtree(path)
    return doomed


def read_field(block: str) -> str:
    match = re.search(r"^- Read: (.*(?:\n  .*)*)", block, re.MULTILINE)
    return match[1] if match else ""


def normalized_url(url: str) -> str:
    return url.strip().lower().split("#")[0].removesuffix("/")


def check(date: str, fact_sheet: Path | None = None) -> list[str]:
    """Problems between a fact sheet's Read fields and the cache folder; none when they agree.

    Each Read field must begin with a status. Facts that claim a read must name cache files that exist, unless the
    field says "cache automatic". Every cache file starts with its URL, and no two files hold the same URL.
    """
    sheet = fact_sheet or STATE_FOLDER / "runs" / date / "fact_sheet.md"
    folder = cache_folder(date)
    problems = []
    blocks = re.split(r"^### (F-\d+)\b", sheet.read_text(encoding="utf-8"), flags=re.MULTILINE)[1:]
    for fact, block in zip(blocks[::2], blocks[1::2]):
        read = read_field(block)
        status = next((s for s in READ_STATUSES if read.lower().startswith(s)), None)
        if status is None:
            problems.append(f"{fact}: Read must begin with full document, passages only, excerpt only or not read")
            continue
        if "cache automatic" in read.lower():
            continue
        names = CACHE_NAME.findall(read)
        if not names and status in ("full document", "passages only"):
            problems.append(f"{fact}: Read names no cache file")
        problems += [f"{fact}: cache file {name} not found" for name in names if not (folder / name).is_file()]
    by_url: dict[str, list[str]] = {}
    for path in sorted(folder.glob("*.md")) if folder.is_dir() else []:
        with path.open("rb") as file:
            first = file.readline().decode("utf-8", errors="replace")
        if first.startswith("URL: "):
            by_url.setdefault(normalized_url(first[5:]), []).append(path.name)
        else:
            problems.append(f'{path.name}: first line must be "URL: <url>"')
    problems += [f"{', '.join(names)}: same URL; keep one file per source" for names in by_url.values() if len(names) > 1]
    return problems


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Manage the short-lived cache of sources phase A read.")
    what = parser.add_mutually_exclusive_group(required=True)
    what.add_argument("--prune", action="store_true", help=f"delete all but the newest {SOURCE_CACHE_KEEP} date folders")
    what.add_argument("--check", metavar="DATE", help="compare the date's fact sheet Read fields with its cache folder")
    parser.add_argument("--keep", type=int, default=SOURCE_CACHE_KEEP, help="date folders to keep, with --prune")
    args = parser.parse_args(argv)
    if args.check:
        problems = check(args.check)
        print("\n".join(problems) if problems else "Source cache is consistent with the fact sheet.")
        if problems:
            raise SystemExit(1)
        return
    removed = prune(args.keep)
    print(f"Removed {len(removed)} source cache folder(s)" + (f": {', '.join(p.name for p in removed)}" if removed
                                                             else ""))


if __name__ == "__main__":
    main()
