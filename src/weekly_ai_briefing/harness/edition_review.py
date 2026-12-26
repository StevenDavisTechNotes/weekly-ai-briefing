"""Checks that the finished edition was compared with the verified facts, part by part, and every difference settled.

A fresh session writes state/runs/<date>/edition_check.md as prompts/D_writing/edition_check.md says, and the writing
session settles each difference there. This finds a part nobody compared, a difference left open, and wording marked
fixed that the edition still has.

Run it as `uv run weekly-ai-briefing check-edition-review <date>`.
"""

import re

from weekly_ai_briefing.config import MARKDOWN_FOLDER
from weekly_ai_briefing.edition.bottom_matter import split_bottom_matter
from weekly_ai_briefing.edition.checks import parts
from weekly_ai_briefing.generation.run_metrics import runs_folder
from weekly_ai_briefing.generation.verified_facts import blocks, part
from weekly_ai_briefing.harness.drafts import read_clean

PART_LINE = re.compile(r"^- (.+): (\d+) statements compared\b", re.MULTILINE)
QUOTED = re.compile(r'^- Edition: "(.+)"\s*$', re.MULTILINE)
SETTLED = re.compile(r"^- Settled: (fixed|kept: \S.*)", re.MULTILINE)


def plain(text: str) -> str:
    return " ".join(text.split())


def review_problems(edition: str, review: str) -> list[str]:
    _, body = split_bottom_matter(edition)
    compared = {title.strip() for title, _ in PART_LINE.findall(part(review, "Parts"))}
    problems = [f"part not compared: {title}" for title, _ in parts(body) if title.strip() not in compared]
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


def check_review(date: str) -> tuple[int, list[str]]:
    """The number of differences the comparison found, and what is still open."""
    review = read_clean(runs_folder() / date / "edition_check.md")
    edition = read_clean(MARKDOWN_FOLDER / f"{date}-claude.md")
    return len(blocks(part(review, "Differences"))), review_problems(edition=edition, review=review)
