"""Splits an edition into the sections that are voiced and linked on their own."""

import re
from typing import NamedTuple

from weekly_ai_briefing.config import SECTION_HEADING, TEXT_ONLY_SECTIONS

SECTION_HEADING_LINE = re.compile(SECTION_HEADING, re.MULTILINE)


class Section(NamedTuple):
    title: str
    markdown: str


def is_text_only(section: Section) -> bool:
    """Text-only sections have no mp3; the page shows only their text."""
    return section.title.lower() in TEXT_ONLY_SECTIONS


def split_sections(markdown: str) -> list[Section]:
    """Splits a briefing on its '##' headings; any preamble joins the first section."""
    parts = SECTION_HEADING_LINE.split(markdown)
    preamble, rest = parts[0], parts[1:]
    if not rest:
        raise ValueError("Briefing has no '##' section headings")
    sections = [
        Section(title=heading.lstrip("#").strip(), markdown=heading + body)
        for heading, body in zip(rest[0::2], rest[1::2])
    ]
    first = sections[0]
    sections[0] = first._replace(markdown=preamble + first.markdown)
    return sections
