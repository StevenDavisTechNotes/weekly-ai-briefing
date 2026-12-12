import re

from weekly_ai_briefing.pronunciation.markup import drop_pronouncers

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
