"""Where an edition's files live and how they are named."""

import re
from pathlib import Path

from weekly_ai_briefing.config import BRIEFING_PATTERN, EDITION_PREFIX, HTML_FOLDER, SITE_URL

BRIEFING_FILENAME = re.compile(BRIEFING_PATTERN)


def edition_name(date: str) -> str:
    """Names an edition's mp3 folder and its GitHub release tag."""
    return f"{EDITION_PREFIX}{date}"


def mp3_filename(briefing_stem: str, number: int) -> str:
    """Names the mp3 of the 1-based section number of a briefing."""
    return f"{briefing_stem}-{number:02d}.mp3"


def page_path(date: str) -> Path:
    """Returns where an edition's html page is written."""
    return HTML_FOLDER / f"{date}-ai-outlook-briefing.html"


def edition_page_url(briefing_stem: str) -> str:
    """Returns the public URL of a briefing's page (see publishing/site.py)."""
    return f"{SITE_URL}{HTML_FOLDER.as_posix()}/{briefing_stem}.html"


def list_briefings(folder: Path) -> list[tuple[str, Path]]:
    """Returns (date string, path) of every YYYY-MM-DD-ai-outlook-briefing.md, newest first."""
    found = [(match.group(1), path) for path in folder.iterdir() if (match := BRIEFING_FILENAME.fullmatch(path.name))]
    return sorted(found, reverse=True)  # ISO dates sort lexicographically


def latest_briefing(folder: Path) -> tuple[Path, str]:
    """Returns (path, date string) of the newest YYYY-MM-DD-ai-outlook-briefing.md."""
    briefings = list_briefings(folder)
    if not briefings:
        raise FileNotFoundError(f"No YYYY-MM-DD-ai-outlook-briefing.md files in {folder}")
    date, path = briefings[0]
    return path, date
