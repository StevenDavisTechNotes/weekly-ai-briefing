"""Looks for each fact's quotations and figures in the saved copy of its source.

It only sorts the work: a quotation or figure that is not found is where to look first, and one that is found can still
be misread. Figures marked "derived" are skipped, as are years and small whole numbers, which prove nothing. Other
matter between the lines of a quotation is skipped, and figures given in another unit accepted, so a misreading can
still pass.

Run it as `uv run weekly-ai-briefing check-quotes <date> [FILE] [--facts 21-40]`; the file defaults to the fact sheet.
"""

import re
import unicodedata
from collections.abc import Iterator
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
    r"(?<=\])\([^()\s]*(?:\([^()\s]*\)[^()\s]*)*(?: \"[^\"]*\")?\)|\\[A-Za-z]+|</?[A-Za-z][^<>\n]{0,200}>",
)  # link targets, LaTeX commands, HTML tags
# A comma or semicolon belongs to the URL unless a space or bracket follows it.
URL = re.compile(r"https?://(?:[^\s)>;,\]]|[;,](?=[^\s)>\]]))+")
NOT_A_FIGURE = re.compile(  # URLs, dates with or without a year, ids
    r"https?://\S+|\b\d{4}-\d{2}(?:-\d{2})?\b|\b(?:0[1-9]|1[0-2])-(?:0[1-9]|[12]\d|3[01])\b"
    r"|\b(?:B|D|F|M|W)\d?-\d+\b|\barXiv:\S+",
    re.IGNORECASE,
)
ISO_DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
ANY_NUMBER = re.compile(r"\d{1,3}(?:,\d{3})+(?!\d)(?:\.\d+)?|\d+(?:\.\d+)?")  # a comma only between thousands
NUMBER = re.compile(rf"(?<![\w.])(?:{ANY_NUMBER.pattern})")
ARITHMETIC = re.compile(r"\d ?[-+/*x\u00d7\u2212] ?\(?\d[^=]*=")  # "144.70 / 83 - 1 =": what follows is derived
LAYOUT_BREAK = re.compile(r"[\n\f|]|[ \t]{2,}")  # where a line, page, table cell or column ends
WORD_BREAK = re.compile(r"[\s\-\u2010-\u2015/]+")
TWICE = re.compile(r"(?<![\w.])(\S{1,40}?)\1(?!\w)")  # arXiv's HTML gives a formula twice: "2.82.8"
WIDEST_GAP = 400  # normalized characters of another column between two lines of a quotation
FEWEST_DIGITS = 3  # with fewer, the same digits at another scale prove nothing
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


def laid_out(source: str) -> tuple[str, set[int]]:
    """The squeezed source, and the places in it where a line, page, cell or column ends."""
    pieces = [squeezed(piece) for piece in LAYOUT_BREAK.split(MARKUP.sub("", source))]
    breaks = {0}
    length = 0
    for piece in pieces:
        length += len(piece)
        breaks.add(length)
    return "".join(pieces), breaks


def places(piece: str, text: str, first: int, last: int) -> Iterator[int]:
    """Where the piece stands in text[first:last]."""
    found = text.find(piece, first, last)
    while found != -1:
        yield found
        found = text.find(piece, found + 1, last)


def is_split(quote: str, text: str, breaks: set[int]) -> bool:
    """Whether the quotation stands in the text with other matter between its lines: a second column, a page number.

    It may be interrupted only between two words, where the layout breaks before or after the interruption.
    """
    words = [word for word in map(squeezed, WORD_BREAK.split(quote)) if word]
    wanted = "".join(words)
    starts = [0]
    for word in words[:-1]:
        starts.append(starts[-1] + len(word))

    def follows(start: int, place: int) -> bool:
        length = 0
        while start + length < len(wanted) and wanted[start + length] == text[place + length : place + length + 1]:
            length += 1
        if start + length == len(wanted):
            return True
        cut = max((found for found in starts if start < found <= start + length), default=None)
        if cut is None:
            return False
        end = place + cut - start
        piece = wanted[cut : cut + SHORTEST_PIECE]
        return any(
            (end in breaks or found in breaks) and follows(start=cut, place=found)
            for found in places(piece=piece, text=text, first=end + 1, last=end + WIDEST_GAP)
        )

    openings = places(piece=wanted[:SHORTEST_PIECE], text=text, first=0, last=len(text))
    return any(follows(start=0, place=found) for found in openings)


def digits(number: str) -> str:
    """Its digits without leading and trailing zeros, the same in any unit: 439.0 billion and 4,390 hundred million."""
    return number.replace(",", "").replace(".", "").strip("0")


def copy_text(path: Path) -> str:
    """A saved copy's text; for arXiv's HTML followed by the text with each doubled formula given once."""
    text = path.read_text(encoding="utf-8", errors="replace")
    return f"{text}\n{TWICE.sub(r'\1', text)}" if "arxiv.org/" in text.partition("\n")[0] else text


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
        clause = NOT_A_FIGURE.sub(" ", clause)
        if "derived" in clause.lower() or ARITHMETIC.search(clause):
            continue
        for number in NUMBER.findall(clause):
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
    text, breaks = laid_out(source)
    numbers = ANY_NUMBER.findall(ISO_DATE.sub(" ", source))
    values = {number_value(number) for number in numbers}
    scaled = {digits(number) for number in numbers}

    def is_quoted(quote: str) -> bool:
        return all(
            squeezed(piece) in text or is_split(quote=piece, text=text, breaks=breaks)
            for piece in OMISSION.split(LINK.sub(r"\1", quote))
            if len(squeezed(piece)) >= SHORTEST_PIECE
        )

    def is_stated(figure: str) -> bool:
        return number_value(figure) in values or (len(digits(figure)) >= FEWEST_DIGITS and digits(figure) in scaled)

    return Finding(
        id=fact.id,
        quotes=[quote for quote in quotations(fact.field("Source text")) if not is_quoted(quote)],
        figures=[figure for figure in stated_figures(fact) if not is_stated(figure)],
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
        source = "\n".join(copy_text(copy) for copy in copies)
        finding = compare(fact=fact, source=source)
        if finding.quotes or finding.figures:
            findings.append(finding)
    return len(facts), findings
