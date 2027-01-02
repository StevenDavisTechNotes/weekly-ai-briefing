"""The part of the previous edition that phase D may read: its Orientation and metadata, so as not to repeat it."""

from pathlib import Path

from weekly_ai_briefing.config import MARKDOWN_FOLDER
from weekly_ai_briefing.edition.bottom_matter import format_bottom_matter, split_bottom_matter
from weekly_ai_briefing.edition.checks import parts
from weekly_ai_briefing.edition.files import list_briefings


def previous_edition(date: str) -> Path | None:
    """The latest edition in editions/markdown_format/ dated before `date`, if any."""
    if not MARKDOWN_FOLDER.is_dir():
        return None
    return next((path for published, path in list_briefings(MARKDOWN_FOLDER) if published < date), None)


def orientation_and_metadata(markdown: str) -> str:
    """An edition cut down to its Orientation part and its five-key metadata block."""
    bottom_matter, body = split_bottom_matter(markdown)
    orientation = next(
        (f"## {title}\n{text.strip()}\n" for title, text in parts(body) if title.startswith("Orientation")),
        "",
    )
    if bottom_matter is None:
        return orientation
    return f"{orientation}\n{format_bottom_matter(bottom_matter._replace(indicators=()))}"
