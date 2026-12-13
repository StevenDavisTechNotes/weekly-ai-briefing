import re
from collections.abc import Container

from weekly_ai_briefing.pronunciation.markup import drop_pronouncers

# Abbreviations whose periods the engine would voice as a sentence-end pause ("U.S. Treasury"); it says the same
# words without them. "e.g." and "i.e." are spelled out, which the engine would not guess from "eg".
SPOKEN_ABBREVIATIONS = {"e.g.": "for example", "i.e.": "that is"}
DOTTED_INITIALISM = re.compile(r"(?<!\w)(?:\w\.){2,}")
ABBREVIATION = re.compile(r"(?<!\w)(St|No(?=\. ?\d)|Vol|Dr|Mr|Mrs|Ms|Jr|Sr|Inc|Corp|Ltd|Co|vs|etc)\.")


def drop_abbreviation_periods(text: str) -> str:
    """Removes the periods inside and after abbreviations so sentence splitting and the voice do not stop there."""
    for written, spoken in SPOKEN_ABBREVIATIONS.items():
        text = re.sub(rf"(?<!\w){re.escape(written)}", spoken, text, flags=re.IGNORECASE)
    text = DOTTED_INITIALISM.sub(lambda m: m.group().replace(".", ""), text)
    return ABBREVIATION.sub(r"\1", text)


# A pipe table: header row, delimiter row (|---|:--:|), then any rows with a pipe.
MARKDOWN_TABLE = re.compile(
    r"^.*\|.*\n"
    r"(?=[-:| \t]*\|)[-:| \t]*-[-:| \t]*(?:\n|$)"
    r"(?:.*\|.*(?:\n|$))*",
    re.MULTILINE,
)


def markdown_to_speech_text(markdown: str) -> str:
    """Strips markdown syntax so the TTS engine doesn't read it aloud."""
    text = re.sub(r"`{3}.*?`{3}", "", markdown, flags=re.DOTALL)
    text = drop_pronouncers(text)  # the audio says each name by its pronunciation instead
    text = MARKDOWN_TABLE.sub("", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)  # images
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)  # links -> label
    text = re.sub(r"\[\^[^\]]+\]", "", text)  # footnote references like [^1]
    text = re.sub(r"https?://\S+", "", text)  # bare URLs
    text = re.sub(r"^\s*-{3,}\s*$", "", text, flags=re.MULTILINE)  # rules
    # Headings: drop the hashes, end with a period so the voice pauses.
    text = re.sub(
        r"^#{1,6}\s*(.+?)\s*#*\s*$",
        lambda m: m.group(1).rstrip(".:") + ".",
        text,
        flags=re.MULTILINE,
    )
    text = re.sub(r"^\s*(?:[-*+]|\d+\.)\s+", "", text, flags=re.MULTILINE)  # bullets
    text = re.sub(r"^\s*>\s?", "", text, flags=re.MULTILINE)  # quotes
    text = re.sub(r"(\*\*|__|\*|_|`)", "", text)  # emphasis / inline code
    text = drop_abbreviation_periods(text)
    text = re.sub(r"[ \t]+", " ", text)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


MIN_SENTENCE_CHARS = 25  # a shorter piece ("U.S.", "Dr.") is voiced together with a neighbouring sentence


def split_sentences(text: str) -> list[tuple[str, bool]]:
    """Splits speech text into (sentence, ends its paragraph) pairs, in order.

    A piece shorter than MIN_SENTENCE_CHARS is joined to the sentence after it, or to the one before if it ends
    the paragraph.
    """
    units: list[tuple[str, bool]] = []
    for paragraph in re.split(r"\n\s*\n", text):
        sentences: list[str] = []
        pending = ""
        for sentence in re.split(r"(?<=[.!?])\s+", paragraph.strip()):
            pending = f"{pending} {sentence}".strip()
            if len(pending) >= MIN_SENTENCE_CHARS:
                sentences.append(pending)
                pending = ""
        if pending:
            if sentences:
                sentences[-1] = f"{sentences[-1]} {pending}"
            else:
                sentences.append(pending)
        units += [(sentence, False) for sentence in sentences]
        if sentences:
            units[-1] = (units[-1][0], True)
    return units


# What the engine may get wrong and drop_abbreviation_periods does not handle: a word with periods inside it or a
# short capitalized word and a period before a lowercase word or number ("Gov. said").
LIKELY_ABBREVIATION = re.compile(
    r"(?<![\w.])(?:(?=[A-Za-z.]*[A-Za-z])\w{1,4}(?:\.\w{1,4})+\.?|[A-Z][a-z]{1,3}\.(?=\s+[a-z0-9]))(?!\w)",
)
CONTEXT_CHARS = 60


def likely_abbreviations(markdown: str, known: Container[str] = ()) -> dict[str, str]:
    """Maps each abbreviation with a period in the markdown's speech that has no rule to its first context.

    known holds the names with a pronouncer. Initialisms like "U.S." are handled by drop_abbreviation_periods.
    """
    handled = {m.replace(".", "") for m in DOTTED_INITIALISM.findall(markdown)}
    speech = markdown_to_speech_text(markdown)
    found: dict[str, str] = {}
    for match in LIKELY_ABBREVIATION.finditer(speech):
        token = match.group()
        if token not in known and token not in handled:
            before = speech[max(0, match.start() - CONTEXT_CHARS) : match.start()].split("\n")[-1]
            after = speech[match.end() : match.end() + CONTEXT_CHARS].split("\n")[0]
            found.setdefault(token, f"...{before}{token}{after}...")
    return found
