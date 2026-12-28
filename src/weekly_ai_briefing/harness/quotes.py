"""Looks for each fact's quotations and figures in the saved copy of its source.

It only sorts the work: a quotation or figure that is not found is where to look first, and one that is found can still
be misread. Figures marked "derived" are skipped, as are years and small whole numbers, which prove nothing.

Run it as `uv run weekly-ai-briefing check-quotes <date> [FILE] [--facts 21-40]`; the file defaults to the fact sheet.
"""

import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path

from weekly_ai_briefing.generation.source_cache import CACHE_NAME, cache_folder, copies_of, normalized_url, url_of
from weekly_ai_briefing.harness.drafts import DraftFact, parse_facts, read_clean, sheet_path
from weekly_ai_briefing.harness.fetching import target_folder

SHORTEST_QUOTE = 12  # characters; shorter ones are names and labels
SHORTEST_PIECE = 8  # normalized characters of a quotation between two ellipses
SMALLEST_FIGURE = 13  # smaller whole numbers are often spelled out in the source
# A straight quotation opens after a space or bracket and closes before a space or punctuation, so the text between two
# quotations is not one, and curly quotation marks may stand inside it.
QUOTE = re.compile(
    r'(?<![^\s(\[;:,])"(?=\S)(.+?)(?<=\S)"(?=[\s).,;:\]]|$)'
    r"|\u201c([^\u201c\u201d]+(?:\u201c[^\u201c\u201d]*\u201d[^\u201c\u201d]*)*)\u201d",
    re.DOTALL,
)
LINK = re.compile(r"\[([^\]]*)\]\([^()\s]*\)")  # a markdown link inside a quotation: its text is quoted
OMISSION = re.compile(r"\.\.\.|\u2026|\[[^\]]*\]")
MARKUP = re.compile(
    r"(?<=\])\([^()\s]*(?:\([^()\s]*\)[^()\s]*)*(?: \"[^\"]*\")?\)|\\[A-Za-z]+",
)  # link targets, LaTeX commands
# A comma or semicolon belongs to the URL unless a space or bracket follows it.
URL = re.compile(r"https?://(?:[^\s)>;,\]]|[;,](?=[^\s)>\]]))+")
NOT_A_FIGURE = re.compile(
    r"https?://\S+|\b\d{4}-\d{2}(?:-\d{2})?\b|\b(?:B|D|F|M|W)\d?-\d+\b|\barXiv:\S+",
    re.IGNORECASE,
)
NUMBER = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?")
ANY_NUMBER = re.compile(r"\d[\d,]*(?:\.\d+)?")
YEARS = range(1900, 2101)


@dataclass(frozen=True)
class Finding:
    """What of one fact is not in its saved sources; `no_copy` when none of them is saved."""

    id: str
    quotes: list[str]
    figures: list[str]
    no_copy: bool = False


def squeezed(text: str) -> str:
    """Only the letters, digits, percent signs and decimal points, so that markup and line breaks do not matter."""
    plain = unicodedata.normalize("NFKC", MARKUP.sub("", text)).lower()
    return re.sub(r"[^a-z0-9%.]+|\.(?!\d)", "", plain)


def number_value(number: str) -> str:
    """The number without separators or trailing zeros, so that 1,200 and 1200.0 agree."""
    plain = number.replace(",", "")
    return plain.rstrip("0").rstrip(".") if "." in plain else plain


def quotations(text: str) -> list[str]:
    """The quotations of a field that are long enough to look for."""
    return [found for pair in QUOTE.findall(text) if len(found := pair[0] or pair[1]) >= SHORTEST_QUOTE]


def stated_figures(fact: DraftFact) -> list[str]:
    """The numbers of the Figures field that a source should carry, as written."""
    found = []
    for clause in re.split(r";|\n|\. ", fact.field("Figures")):
        if "derived" in clause.lower():
            continue
        for number in NUMBER.findall(NOT_A_FIGURE.sub(" ", clause)):
            number = number.rstrip(",")
            if "." not in number and (
                int(number.replace(",", "")) < SMALLEST_FIGURE or number.isdigit() and int(number) in YEARS
            ):
                continue
            found.append(number)
    return list(dict.fromkeys(found))


def saved_copies(fact: DraftFact, date: str) -> list[Path]:
    """For each of the fact's sources verification's live copy, else research's, and the files the Read field names."""
    live_folder = target_folder(date=date, verification=True)
    folder = cache_folder(date)
    found: list[Path] = []
    live_urls: set[str] = set()
    for url in URL.findall(fact.field("Source")):
        live = copies_of(url=url, folder=live_folder)
        if live:
            live_urls.add(normalized_url(url))
        found += live or copies_of(url=url, folder=folder)
    for name in CACHE_NAME.findall(fact.field("Read")):
        path = folder / name
        # An old copy must not hide that the page has changed since.
        if name.endswith(".md") and path.is_file() and url_of(path) not in live_urls:
            found.append(path)
    return list(dict.fromkeys(found))


def compare(fact: DraftFact, source: str) -> Finding:
    """The fact's quotations and figures that the source text does not contain."""
    haystack = squeezed(source)
    numbers = {number_value(number) for number in ANY_NUMBER.findall(source)}

    def is_quoted(quote: str) -> bool:
        pieces = [squeezed(piece) for piece in OMISSION.split(LINK.sub(r"\1", quote))]
        return all(piece in haystack for piece in pieces if len(piece) >= SHORTEST_PIECE)

    return Finding(
        id=fact.id,
        quotes=[quote for quote in quotations(fact.field("Source text")) if not is_quoted(quote)],
        figures=[figure for figure in stated_figures(fact) if number_value(figure) not in numbers],
    )


def check_quotes(date: str, path: Path | None = None, numbers: range | None = None) -> tuple[int, list[Finding]]:
    """How many facts were looked at, and the ones with something to look at first."""
    facts = parse_facts(read_clean(path or sheet_path(date)))
    if numbers is not None:
        facts = [fact for fact in facts if int(fact.id.rsplit("-", 1)[1]) in numbers]
    if not facts:
        raise ValueError(f"no facts to check in {path or sheet_path(date)}")
    findings = []
    for fact in facts:
        copies = saved_copies(fact=fact, date=date)
        if not copies:
            findings.append(Finding(id=fact.id, quotes=[], figures=[], no_copy=True))
            continue
        source = "\n".join(copy.read_text(encoding="utf-8", errors="replace") for copy in copies)
        finding = compare(fact=fact, source=source)
        if finding.quotes or finding.figures:
            findings.append(finding)
    return len(facts), findings
