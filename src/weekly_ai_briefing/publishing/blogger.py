"""Blogger export: writes an edition as a Blogger import file.

editions/blogger_format/<same stem>.xml is an Atom feed holding one post, which Blogger accepts under
Settings > Manage blog > Import content. The statement_of_intent.md beside the briefing is converted the
same way, so the public statement is always re-exported with each briefing.
"""

import re
import xml.etree.ElementTree as ET
from datetime import UTC, datetime
from pathlib import Path

from weekly_ai_briefing.config import (
    AUTHOR,
    BLOGGER_FOLDER,
    LABEL,
    MARKDOWN_FOLDER,
    POST_TITLE,
    STATEMENT_OF_INTENT,
    STATEMENT_TITLE,
)
from weekly_ai_briefing.edition.bottom_matter import split_bottom_matter
from weekly_ai_briefing.edition.files import latest_briefing
from weekly_ai_briefing.rendering.markdown_html import markdown_to_html, strip_heading

BRIEFING_DATE = re.compile(r"(\d{4}-\d{2}-\d{2})")

ATOM_NS = "http://www.w3.org/2005/Atom"
KIND_SCHEME = "http://schemas.google.com/g/2005#kind"
KIND_POST = "http://schemas.google.com/blogger/2008/kind#post"
LABEL_SCHEME = "http://www.blogger.com/atom/ns#"


def post_moment(source: Path) -> datetime:
    """Uses the briefing date in the file name, else the file's modified time."""
    if match := BRIEFING_DATE.search(source.stem):
        return datetime.fromisoformat(match.group(1)).replace(hour=12, tzinfo=UTC)
    return datetime.fromtimestamp(source.stat().st_mtime, tz=UTC)


def build_feed(title: str, body_html: str, timestamp: str, post_id: str) -> ET.ElementTree[ET.Element]:
    ET.register_namespace("", ATOM_NS)

    def child(parent: ET.Element, tag: str, text: str | None = None, **attributes: str) -> ET.Element:
        element = ET.SubElement(parent, f"{{{ATOM_NS}}}{tag}", attributes)
        element.text = text
        return element

    feed = ET.Element(f"{{{ATOM_NS}}}feed")
    child(feed, "id", "tag:blogger.com,1999:blog-0")
    child(feed, "updated", timestamp)
    child(feed, "title", LABEL, type="text")
    child(feed, "generator", "Blogger", uri="http://www.blogger.com", version="7.00")

    entry = child(feed, "entry")
    child(entry, "id", f"tag:blogger.com,1999:blog-0.post-{post_id}")
    child(entry, "published", timestamp)
    child(entry, "updated", timestamp)
    child(entry, "category", scheme=KIND_SCHEME, term=KIND_POST)
    child(entry, "category", scheme=LABEL_SCHEME, term=LABEL)
    child(entry, "title", title, type="text")
    child(entry, "content", body_html, type="html")
    author = child(entry, "author")
    child(author, "name", AUTHOR)
    ET.indent(feed)
    return ET.ElementTree(feed)


def convert(source: Path, output_dir: Path = BLOGGER_FOLDER) -> Path:
    """Writes output_dir/<source stem>.xml and returns its path."""
    markdown = source.read_text(encoding="utf-8")
    moment = post_moment(source)
    timestamp = moment.strftime("%Y-%m-%dT%H:%M:%S.000Z")
    post_id = re.sub(r"\D", "", timestamp)[:14]
    title = STATEMENT_TITLE if source.name == STATEMENT_OF_INTENT else f"{POST_TITLE} - {moment.date().isoformat()}"
    _, body = split_bottom_matter(markdown)
    feed = build_feed(title, markdown_to_html(strip_heading(body)), timestamp, post_id)
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / f"{source.stem}.xml"
    feed.write(output_path, encoding="utf-8", xml_declaration=True)
    return output_path


def convert_edition(source: Path | None = None) -> list[Path]:
    """Converts source (default: the latest briefing) and the statement of intent beside it; returns the files."""
    if source is None:
        source, _ = latest_briefing(MARKDOWN_FOLDER)
    sources = [source]
    statement = source.parent / STATEMENT_OF_INTENT
    if statement.is_file() and statement.resolve() != source.resolve():
        sources.append(statement)
    return [convert(path) for path in sources]
