"""Converts the subset of markdown the briefings use into HTML."""

import html
import re

from weekly_ai_briefing.pronunciation.markup import drop_pronouncers

HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
RULE = re.compile(r"^\s*(?:-{3,}|\*{3,}|_{3,})\s*$")
BULLET = re.compile(r"^\s*[-*+]\s+(.*)$")
NUMBERED = re.compile(r"^\s*\d+[.)]\s+(.*)$")
TABLE_DELIMITER = re.compile(r"^\s*\|?\s*:?-+:?\s*(?:\|\s*:?-+:?\s*)*\|?\s*$")
FOOTNOTE_DEFINITION = re.compile(r"^\[\^([^\]\s]+)\]:\s*(.*)$")
FOOTNOTE_REFERENCE = re.compile(r"\[\^([^\]\s]+)\]")


def footnote_id(escaped_label: str) -> str:
    """Returns the anchor id of the footnote with the given HTML-escaped label."""
    return "fn-" + escaped_label.replace('"', "&quot;")


def inline_html(text: str) -> str:
    """Escapes text and renders inline code, footnote references, links, bold and italics.

    Pronouncers are for the audio only, so readers see the bare name.
    """
    text = drop_pronouncers(html.escape(text, quote=False))
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = FOOTNOTE_REFERENCE.sub(
        lambda m: f'<sup><a href="#{footnote_id(m.group(1))}">[{m.group(1)}]</a></sup>',
        text,
    )
    text = re.sub(
        r"\[([^\]]+)\]\(([^)\s]+)\)",
        lambda m: f'<a href="{m.group(2).replace('"', "&quot;")}">{m.group(1)}</a>',
        text,
    )
    text = re.sub(r"(\*\*|__)(?=\S)(.+?)(?<=\S)\1", r"<strong>\2</strong>", text)
    return re.sub(r"(?<![*\w])\*(?=\S)(.+?)(?<=\S)\*(?![*\w])", r"<em>\1</em>", text)


def table_cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def table_html(lines: list[str]) -> str:
    """Renders a pipe table: header row, delimiter row, body rows."""
    header = "".join(f"<th>{inline_html(cell)}</th>" for cell in table_cells(lines[0]))
    rows = [
        "<tr>" + "".join(f"<td>{inline_html(cell)}</td>" for cell in table_cells(line)) + "</tr>" for line in lines[2:]
    ]
    return f'<table border="1"><thead><tr>{header}</tr></thead><tbody>{"".join(rows)}</tbody></table>'


def is_table_start(lines: list[str], index: int) -> bool:
    return "|" in lines[index] and index + 1 < len(lines) and bool(TABLE_DELIMITER.match(lines[index + 1]))


def take_while(lines: list[str], index: int, pattern: re.Pattern[str]) -> tuple[list[str], int]:
    """Collects the captured text of consecutive lines matching pattern."""
    items: list[str] = []
    while index < len(lines) and (match := pattern.match(lines[index])):
        items.append(match.group(1))
        index += 1
    return items, index


def footnotes_html(lines: list[str], index: int) -> tuple[str, int]:
    """Renders consecutive '[^label]: text' lines as a list whose items the references link to."""
    items: list[str] = []
    while index < len(lines) and (match := FOOTNOTE_DEFINITION.match(lines[index])):
        label = html.escape(match.group(1), quote=False)
        items.append(f'<li id="{footnote_id(label)}">[{label}] {inline_html(match.group(2))}</li>')
        index += 1
    return '<ul class="footnotes" style="list-style:none;padding-left:0">' + "".join(items) + "</ul>", index


def take_paragraph(lines: list[str], index: int) -> tuple[str, int]:
    """Joins lines up to the next blank line or block-level element."""
    parts: list[str] = []
    while index < len(lines) and lines[index].strip() and not starts_block(lines, index):
        parts.append(lines[index].strip())
        index += 1
    return " ".join(parts), index


def starts_block(lines: list[str], index: int) -> bool:
    line = lines[index]
    return any(p.match(line) for p in (HEADING, RULE, BULLET, NUMBERED, FOOTNOTE_DEFINITION)) or is_table_start(
        lines,
        index,
    )


def markdown_to_html(markdown: str) -> str:
    """Converts the subset of markdown the briefings use into HTML blocks."""
    lines = markdown.splitlines()
    blocks: list[str] = []
    index = 0
    while index < len(lines):
        line = lines[index]
        if not line.strip():
            index += 1
        elif heading := HEADING.match(line):
            level = len(heading.group(1))
            blocks.append(f"<h{level}>{inline_html(heading.group(2))}</h{level}>")
            index += 1
        elif RULE.match(line):
            blocks.append("<hr />")
            index += 1
        elif FOOTNOTE_DEFINITION.match(line):
            block, index = footnotes_html(lines, index)
            blocks.append(block)
        elif is_table_start(lines, index):
            end = index + 2
            while end < len(lines) and "|" in lines[end] and lines[end].strip():
                end += 1
            blocks.append(table_html(lines[index:end]))
            index = end
        elif BULLET.match(line) or NUMBERED.match(line):
            tag, pattern = ("ul", BULLET) if BULLET.match(line) else ("ol", NUMBERED)
            items, index = take_while(lines, index, pattern)
            blocks.append(f"<{tag}>" + "".join(f"<li>{inline_html(item)}</li>" for item in items) + f"</{tag}>")
        else:
            paragraph, index = take_paragraph(lines, index)
            blocks.append(f"<p>{inline_html(paragraph)}</p>")
    return "\n".join(blocks)


def strip_heading(markdown: str) -> str:
    """Drops a leading '# ' heading; the post title is generated instead."""
    return re.sub(r"\A\s*#\s+.+?\s*#*\s*(?:\n|$)", "", markdown, count=1)
