"""The start of phase C's update: saves copies of the state files, then dates last week's evidence.

A fact id without a date is a fact of the edition named in "As of", and the evidence of that week stands under "In the
week to". Both must say when they are from before this week's evidence is added. The state files are written anew from
copies saved first, so a rerun starts from the same place and a failure cannot leave a file empty.

Run it as `uv run weekly-ai-briefing start-update <date> [--force]`.
"""

import os
import re
from pathlib import Path

from weekly_ai_briefing.generation.run_metrics import runs_folder
from weekly_ai_briefing.generation.verified_facts import part

AS_OF = re.compile(r"^As of: (\d{4}-\d{2}-\d{2})", re.MULTILINE)
OWN_FACT = re.compile(r"(?<![/\w-])F-\d+")  # without a date: a fact of the text's own edition
WEEK_LINE = re.compile(r"^(?P<indent> *)- In the week to \d{4}-\d{2}-\d{2}:(?P<rest>.*)$")
CLAIM_HEADING = re.compile(r"^### M-", re.MULTILINE)


def as_of(text: str) -> str:
    found = AS_OF.search(text)
    if found is None:
        raise ValueError('no "As of: <date>" line')
    return found[1]


def dated(text: str) -> str:
    """A model or table as of last week turned into this week's starting text."""
    date = as_of(text)
    head, boundary, tail = OWN_FACT.sub(lambda match: f"{date}/{match[0]}", text).partition("\n## Watching")
    lines: list[str] = []
    dropped: int | None = None  # the indent of a dropped week line, while the lines under it follow
    for line in head.split("\n"):
        if dropped is not None and line.strip():
            if len(line) - len(line.lstrip(" ")) > dropped:
                line = line[2:]
            else:
                dropped = None
        if week := WEEK_LINE.match(line):
            rest = week["rest"].strip()
            if not rest:
                dropped = len(week["indent"])
                continue
            line = f"{week['indent']}- {rest[0].upper()}{rest[1:]}"
        lines.append(line)
    return "\n".join(lines) + boundary + tail


def replace_text(path: Path, text: str) -> None:
    """Writes through a file beside the target, so that a failure cannot leave the target empty."""
    new = path.with_name(f"{path.name}.new")
    new.write_text(text, encoding="utf-8")
    os.replace(new, path)


def start_update(date: str, force: bool = False) -> list[str]:
    """Saves the `_before` copies and writes the starting state files; returns one line per file written."""
    state, run = runs_folder().parent, runs_folder() / date
    planned: list[tuple[Path, Path, str, str]] = []  # state file, copy, source text, starting text
    for name in ("current_model", "state_table", "background"):
        path, copy = state / f"{name}.md", run / f"{name}_before.md"
        source = (copy if copy.is_file() else path).read_text(encoding="utf-8")
        if name == "current_model" and not CLAIM_HEADING.search(part(source, "Claims")):
            raise ValueError(f"{path} has no claims; restore it from git")
        if name == "background":
            start = source
        else:
            if (edition := as_of(source)) >= date:
                raise ValueError(f"{path} is already as of {edition}, and there is no copy from before the update")
            start = dated(source)
        if not force and copy.is_file() and path.read_text(encoding="utf-8") not in (source, start):
            raise ValueError(f"{path} was already revised; --force starts over and loses that")
        planned.append((path, copy, source, start))
    run.mkdir(parents=True, exist_ok=True)
    for _, copy, source, _ in planned:
        if not copy.is_file():
            replace_text(copy, source)
    lines = []
    for path, _, source, start in planned:
        replace_text(path, start)
        if start == source:
            lines.append(f"{path.as_posix()}: unchanged")
        else:
            lines.append(f"{path.as_posix()}: {len(OWN_FACT.findall(source))} fact ids dated {as_of(source)}")
    return lines
