"""Checks that the finished edition was compared with the verified facts, statement by statement, and settled.

A fresh session writes state/runs/<date>/edition_check.md as prompts/D_writing/edition_check.md says: under
`## Statements` the opening words of each statement it compared, with the ids of what it rests on, and under
`## Differences` what does not match, which the writing session settles. This finds a cited passage nobody compared, an
unknown fact id, a difference left open, and wording marked fixed that the edition still has.

Run it as `uv run weekly-ai-briefing check-edition-review <date>`.
"""

import re

from weekly_ai_briefing.config import MARKDOWN_FOLDER
from weekly_ai_briefing.edition.bottom_matter import split_bottom_matter
from weekly_ai_briefing.edition.checks import parts
from weekly_ai_briefing.generation.run_metrics import runs_folder
from weekly_ai_briefing.generation.verified_facts import blocks, part
from weekly_ai_briefing.harness.drafts import parse_facts, read_clean

STATEMENT = re.compile(r'^- "(.+)": (.+)$', re.MULTILINE)
FACT_ID = re.compile(r"\bF-\d+\b")
FOOTNOTES = re.compile(r"(?:\[\^\d+\])+")
SHOWN = 60  # characters of a passage quoted in a problem
QUOTED = re.compile(r'^- Edition: "(.+)"\s*$', re.MULTILINE)
SETTLED = re.compile(r"^- Settled: (fixed|kept: \S.*)", re.MULTILINE)


def plain(text: str) -> str:
    return " ".join(text.split())


def cited_passages(text: str) -> list[str]:
    """What stands before each footnote of a part's prose, back to the footnote before it."""
    prose = "\n".join(line for line in text.splitlines() if not line.startswith(("|", "[^")))
    return [plain(passage) for passage in FOOTNOTES.split(prose)[:-1]]


def statement_problems(body: str, listed: dict[str, str], facts: set[str]) -> list[str]:
    """Parts and cited passages without a statement, and statements that are not in the edition."""
    problems = []
    for title, text in parts(body):
        title = title.strip()
        statements = STATEMENT.findall(listed.get(title, ""))
        if not statements:
            problems.append(f"part not compared: {title}")
            continue
        whole = plain(FOOTNOTES.sub("", text))
        openings = [plain(opening) for opening, _ in statements]
        problems += [f'{title}: not in the edition: "{found}"' for found in openings if found not in whole]
        unknown = {fact for _, ids in statements for fact in FACT_ID.findall(ids)} - facts
        problems += [f"{title}: unknown fact {fact}" for fact in sorted(unknown)]
        problems += [
            f"{title}: no statement listed for: ...{passage[-SHOWN:]}"
            for passage in cited_passages(text)
            if not any(opening in passage for opening in openings)
        ]
    return problems


def review_problems(edition: str, review: str, facts: set[str]) -> list[str]:
    _, body = split_bottom_matter(edition)
    problems = statement_problems(body=body, listed=blocks(part(review, "Statements")), facts=facts)
    text = plain(edition)
    for name, block in blocks(part(review, "Differences")).items():
        quoted, settled = QUOTED.search(block), SETTLED.search(block)
        if quoted is None:
            problems.append(f"difference {name}: no '- Edition: \"...\"' line")
        elif settled is None:
            problems.append(f"difference {name}: not settled")
        elif settled[1] == "fixed" and plain(quoted[1]) in text:
            problems.append(f"difference {name}: marked fixed, but the edition still has its wording")
    return problems


def check_review(date: str) -> tuple[int, int, list[str]]:
    """The statements compared, the differences found, and what is still open."""
    run = runs_folder() / date
    review = read_clean(run / "edition_check.md")
    edition = read_clean(MARKDOWN_FOLDER / f"{date}-claude.md")
    facts = {fact.id for fact in parse_facts(read_clean(run / "verified_facts.md"))}
    statements = sum(len(STATEMENT.findall(block)) for block in blocks(part(review, "Statements")).values())
    differences = len(blocks(part(review, "Differences")))
    return statements, differences, review_problems(edition=edition, review=review, facts=facts)
