"""Merges the drafts of phase B's verifiers into verification.md.

Each verifier writes state/runs/<date>/verification_drafts/V<n>.md with `## Verdicts`, `## Fact corrections` and
`## Flags` for its own slice. The merge puts them in fact order, copies the source-mix counts, and applies every
correction to the fact sheet as a trial. The lead then does the whole-sheet pass in the merged file.

Run it as `uv run weekly-ai-briefing merge-verdicts <date> [--force]`. It writes nothing when a fact has no verdict or
two different ones, a corrected fact has no correction block, or a correction does not apply. With `--progress` it only
says how much each verifier has written so far.
"""

import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from weekly_ai_briefing.generation.run_metrics import VERDICTS, count_lines, metrics, runs_folder
from weekly_ai_briefing.generation.verified_facts import apply_fact_corrections, build, fact_corrections, part
from weekly_ai_briefing.harness.drafts import parse_facts, read_clean, sheet_path

DRAFT_NAME = re.compile(r"V(\d+)\.md")
# A verdict runs on over indented lines.
VERDICT = re.compile(rf"^(?:- )?(F-\d+): ((?:{'|'.join(VERDICTS)})\b.*(?:\n[ \t]+\S.*)*)", re.MULTILINE)
CORRECTION_HEADING = re.compile(r"^### (F-\d+)\b.*$", re.MULTILINE)
NOTHING_FLAGGED = re.compile(r"^(?:- )?none\b[^\n]{0,20}$", re.IGNORECASE | re.MULTILINE)


@dataclass(frozen=True)
class MergedVerdicts:
    """The merged file, or the problems that stop it from being written."""

    text: str
    counts: Counter[str]
    problems: list[str]


def verdict_drafts(date: str) -> list[Path]:
    folder = runs_folder() / date / "verification_drafts"
    drafts = numbered_drafts(folder)
    if not drafts:
        raise FileNotFoundError(f"{folder} holds no verifier drafts named V1.md, V2.md and so on")
    return drafts


def numbered_drafts(folder: Path) -> list[Path]:
    """The folder's V<n>.md files in number order."""
    numbered = {int(name[1]): path for path in folder.glob("V*.md") if (name := DRAFT_NAME.fullmatch(path.name))}
    return [numbered[number] for number in sorted(numbered)]


def progress(date: str) -> list[str]:
    """What each verifier has written so far, and how many facts still have no verdict."""
    facts = {fact.id for fact in parse_facts(read_clean(sheet_path(date)))}
    lines: list[str] = []
    judged: set[str] = set()
    for draft in numbered_drafts(runs_folder() / date / "verification_drafts"):
        verdicts, corrections, _, _ = collect({draft.name: read_clean(draft)})
        judged |= verdicts.keys()
        lines.append(f"{draft.stem}: {len(verdicts)} verdicts, {len(corrections)} correction blocks")
    if not lines:
        lines.append("no verifier has written anything")
    return [*lines, f"{len(facts - judged)} of {len(facts)} facts have no verdict yet"]


def collect(texts: dict[str, str]) -> tuple[dict[str, str], dict[str, str], list[str], list[str]]:
    """The verdicts and correction blocks by fact, the flags, and what the drafts say twice and differently."""
    verdicts: dict[str, str] = {}
    corrections: dict[str, str] = {}
    flags: list[str] = []
    problems: list[str] = []

    def add(found: dict[str, str], fact: str, value: str, what: str, name: str) -> None:
        if found.setdefault(fact, value) != value:
            problems.append(f"{fact}: {name} gives a second, different {what}")

    for name, text in texts.items():
        for match in VERDICT.finditer(part(text, "Verdicts")):
            add(found=verdicts, fact=match[1], value=match[2], what="verdict", name=name)
        pieces = CORRECTION_HEADING.split(part(text, "Fact corrections"))
        for fact, body in zip(pieces[1::2], pieces[2::2], strict=True):
            add(found=corrections, fact=fact, value=body.strip(), what="correction block", name=name)
        flagged = NOTHING_FLAGGED.sub("", part(text, "Flags")).strip()
        if flagged:
            flags.append(flagged)
    return verdicts, corrections, flags, problems


def merge(date: str, sheet: str, texts: dict[str, str], source_mix: list[str]) -> MergedVerdicts:
    verdicts, corrections, flags, problems = collect(texts)
    facts = {fact.id: fact for fact in parse_facts(sheet)}
    if missing := [name for name in facts if name not in verdicts]:
        problems.append(f"no verdict for: {', '.join(missing)}")
    if unknown := sorted((verdicts.keys() | corrections.keys()) - facts.keys()):
        problems.append(f"not in the fact sheet: {', '.join(unknown)}")
    corrected = {name for name, verdict in verdicts.items() if verdict.startswith("corrected")}
    if bare := [name for name in facts if name in corrected and name not in corrections]:
        problems.append(f"corrected without a correction block: {', '.join(bare)}")
    if needless := [name for name in facts if name in corrections and name in verdicts and name not in corrected]:
        problems.append(f"a correction block, but the verdict is not corrected: {', '.join(needless)}")
    lines = [f"- {name}: {verdicts[name]}" for name in facts if name in verdicts]
    correction_blocks = [f"### {name}\n{corrections[name]}\n" for name in facts if name in corrections]
    text = "\n".join(
        [
            f"# Verification\n\nEdition: {date}.\n",
            "## Verdicts\n",
            "\n".join(lines) + "\n",
            *(["## Fact corrections\n", *correction_blocks] if correction_blocks else []),
            "## Source mix\n",
            "\n".join(source_mix) + "\n",
            "## Flags\n",
            "\n".join(flags) + "\n" if flags else "",
        ],
    )
    for name, replacements in fact_corrections(text).items():
        if name not in facts:
            continue
        if not replacements:
            problems.append(f"{name}: the correction block has no '- Field: text' lines")
        try:
            apply_fact_corrections(
                fact=f"### {facts[name].heading}\n\n{facts[name].body}",
                name=name,
                replacements=replacements,
            )
        except ValueError as error:
            problems.append(str(error))
    if not problems:
        build(fact_sheet=sheet, verification=text)
    return MergedVerdicts(
        text=text.rstrip() + "\n",
        counts=Counter(re.split(r"\W", verdict, maxsplit=1)[0] for verdict in verdicts.values()),
        problems=problems,
    )


def write_verification(date: str, force: bool = False) -> tuple[Path, MergedVerdicts]:
    """Writes verification.md if nothing is wrong. An existing one is replaced only with `force`."""
    path = runs_folder() / date / "verification.md"
    if path.is_file() and not force:
        raise ValueError(f"{path} exists; --force replaces it and loses any later edits")
    merged = merge(
        date=date,
        sheet=read_clean(sheet_path(date)),
        texts={draft.name: read_clean(draft) for draft in verdict_drafts(date)},
        source_mix=[
            line
            for line in count_lines(metrics(date, corrected=False))
            if line.startswith(("- Source types", "- Sources over"))
        ],
    )
    if not merged.problems:
        path.write_text(merged.text, encoding="utf-8")
    return path, merged
