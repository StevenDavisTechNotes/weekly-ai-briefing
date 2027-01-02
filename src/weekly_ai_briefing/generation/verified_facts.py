"""Phase B's second output: the fact sheet with the verification's verdicts and corrections applied.

Phase A's fact sheet is never edited after phase A. Phase B writes verdicts and corrections into verification.md, and
this module builds state/runs/<date>/verified_facts.md from the two, so that phases C and D read one file in which every
correction is already applied:

- every fact gets a "- Verdict:" line after its heading; dropped facts are left out;
- a fact's block in verification.md's `## Fact corrections` replaces the named fields of the fact, and a "Heading"
  field replaces the heading text after the fact id;
- a `## Model check` part in verification.md replaces the sheet's, which holds the research drafts' unverified readings;
- a block in `## Section corrections` names a lead-written part of the fact sheet (Model check, Linked chains,
  Coverage check, Research limits) and gives `- Find:` / `- Replace:` pairs, each find matching exactly once there.

The Model check part must hold exactly one line for each claim, watching item and state-table row of the model the
week's research tested (the `_before` copies when phase C has already run, else the current files), and none of the
drafts' readings.

Run it as `uv run weekly-ai-briefing verified <date>`. It stops with an error, and writes nothing, when a fact has no
verdict, a corrected fact has no correction block (or any other fact has one), a correction does not apply cleanly, or
the Model check lacks a line, has two for an item, or still holds the drafts' readings.
"""

import re
from pathlib import Path

from weekly_ai_briefing.generation.run_metrics import runs_folder

VERDICTS = ("confirmed", "corrected", "unconfirmed", "dropped")
VERDICT_LINE = re.compile(rf"^- (?P<id>F-\d+): (?P<verdict>{'|'.join(VERDICTS)})\b", re.MULTILINE)
FACT_HEADING = re.compile(r"^### (?P<id>F-\d+) ", re.MULTILINE)
FIELD_LINE = re.compile(r"^- (?P<name>[A-Za-z][A-Za-z .]*?):(?:[ \t]|$)", re.MULTILINE)
SECTIONS = ("Model check", "Linked chains", "Coverage check", "Research limits")
RAW_READING = re.compile(r"\[(?:D[1-7]|lead)\] ")  # whose reading, in a Model check line merged from the drafts


def verified_path(date: str) -> Path:
    return runs_folder() / date / "verified_facts.md"


def part(text: str, title: str) -> str:
    """The body of the `## title` part of text, empty when absent."""
    found = re.search(rf"^## {re.escape(title)}[ \t]*\n(.*?)(?=^## |\Z)", text, re.MULTILINE | re.DOTALL)
    return found.group(1) if found else ""


def blocks(text: str) -> dict[str, str]:
    """The `### name` blocks of a part, by name."""
    pieces = re.split(r"^### (.+)$", text, flags=re.MULTILINE)
    return {name.strip(): body for name, body in zip(pieces[1::2], pieces[2::2], strict=True)}


def field_spans(text: str) -> list[tuple[str, int, int]]:
    """Each `- Name: text` field of text as (name, start, end), the field running to the next field."""
    starts = list(FIELD_LINE.finditer(text))
    if not starts:
        return []
    ends = [start.start() for start in starts[1:]] + [len(text.rstrip())]
    return [(start["name"], start.start(), end) for start, end in zip(starts, ends, strict=True)]


def fact_corrections(verification: str) -> dict[str, list[tuple[str, str]]]:
    parsed = {}
    for fact, body in blocks(part(verification, "Fact corrections")).items():
        parsed[fact] = [(name, body[start:end]) for name, start, end in field_spans(body)]
    return parsed


def apply_fact_corrections(fact: str, name: str, replacements: list[tuple[str, str]]) -> str:
    """The fact with each named field, or its heading text, replaced by the correction block's version."""
    for field, replacement in replacements:
        if field == "Heading":
            text = replacement.removeprefix("- Heading: ")
            fact = re.sub(rf"^(### {name}) .*$", lambda match: f"{match[1]} {text}", fact, count=1, flags=re.MULTILINE)
            continue
        found = [(start, end) for found_name, start, end in field_spans(fact) if found_name == field]
        if len(found) != 1:
            raise ValueError(f"{name}: the correction names field {field!r}, which the fact has {len(found)} times")
        start, end = found[0]
        fact = fact[:start] + replacement.rstrip() + fact[start + len(fact[start:end].rstrip()) :]
    return fact


def apply_section_corrections(sheet: str, verification: str) -> str:
    for section, body in blocks(part(verification, "Section corrections")).items():
        if section not in SECTIONS:
            raise ValueError(f"Section corrections name {section!r}; use one of {', '.join(SECTIONS)}")
        lines = [line for line in body.splitlines() if line.startswith(("- Find: ", "- Replace: "))]
        if len(lines) % 2 or not all(
            line.startswith("- Find: ") == (index % 2 == 0) for index, line in enumerate(lines)
        ):
            raise ValueError(f"{section}: give each '- Find:' line a '- Replace:' line straight after it")
        text = part(sheet, section)
        for find, replace in zip(lines[::2], lines[1::2], strict=True):
            old, new = find.removeprefix("- Find: "), replace.removeprefix("- Replace: ")
            if text.count(old) != 1:
                raise ValueError(f"{section}: {old[:60]!r} matches {text.count(old)} times, not once")
            text = text.replace(old, new)
        sheet = sheet.replace(part(sheet, section), text, 1)
    return sheet


def apply_model_check(sheet: str, verification: str) -> str:
    """The sheet with its Model check replaced by the verification's, when it has one."""
    lines = part(verification, "Model check").strip()
    if not lines:
        return sheet
    replaced, count = re.subn(
        r"(^## Model check[ \t]*\n).*?(?=^## |\Z)",
        lambda match: f"{match[1]}\n{lines}\n\n",
        sheet,
        flags=re.MULTILINE | re.DOTALL,
    )
    if not count:
        raise ValueError("the fact sheet has no '## Model check' part to replace")
    return replaced


def tracked_items(model: str, table: str) -> list[str]:
    """The claim ids, watching-item ids and state-table row names the research has to test."""
    claims = re.findall(r"^### (M-\d+) ", model, re.MULTILINE)
    watching = re.findall(r"^- (W-\d+) ", part(model, "Watching"), re.MULTILINE)
    rows = re.findall(r"^### (.+?)\s*$", part(table, "Row definitions"), re.MULTILINE)
    return [*claims, *watching, *rows]


def line_subjects(line: str, items: list[str]) -> list[str]:
    """The items a Model check line is about: the ids it opens with, or the row name it opens with."""
    text = re.sub(r"^- (?:State[- ]table rows?|State rows?|Rows?)[: ]+", "- ", line, flags=re.IGNORECASE)
    ids = re.match(r"- ((?:[MW]-\d+(?:\s*(?:,|/|and)\s*)?)+)", text)
    if ids:
        return [found for found in re.findall(r"[MW]-\d+", ids[1]) if found in items]
    lowered = text[2:].lower()
    return [item for item in items if not re.match(r"[MW]-\d+$", item) and lowered.startswith(item.lower())]


def check_model_lines(sheet: str, items: list[str]) -> None:
    """Raises when the sheet's Model check lacks a line for an item or has more than one."""
    lines = [line for line in part(sheet, "Model check").splitlines() if line.startswith("- ")]
    counts = {item: 0 for item in items}
    for line in lines:
        for subject in line_subjects(line, items):
            counts[subject] += 1
    missing = [item for item, count in counts.items() if count == 0]
    doubled = [item for item, count in counts.items() if count > 1]
    if missing or doubled:
        raise ValueError(
            "Model check needs exactly one line per claim, watching item and row; "
            f"no line for: {', '.join(missing) or 'none'}; more than one line for: {', '.join(doubled) or 'none'}",
        )


def build(fact_sheet: str, verification: str, items: list[str] | None = None) -> str:
    """The fact sheet with verdict lines, dropped facts removed and every correction applied."""
    verdicts = {match["id"]: match["verdict"] for match in VERDICT_LINE.finditer(part(verification, "Verdicts"))}
    corrections = fact_corrections(verification)
    pieces = re.split(r"^(?=### F-\d+ )", fact_sheet, flags=re.MULTILINE)
    out = [pieces[0]]
    seen: set[str] = set()
    for piece in pieces[1:]:
        heading = FACT_HEADING.match(piece)
        if heading is None:
            raise ValueError(f"cannot read a fact heading in {piece[:60]!r}")
        name = heading["id"].strip()
        seen.add(name)
        # The last fact is followed by the sheet's own `## ` parts, which are kept whatever its verdict.
        fact, boundary, tail = piece.partition("\n## ")
        tail = boundary + tail
        verdict = verdicts.get(name)
        if verdict is None:
            raise ValueError(f"{name} has no verdict in verification.md")
        if (verdict == "corrected") != (name in corrections):
            raise ValueError(f"{name} is {verdict}: only corrected facts take a correction block, and all of them do")
        if verdict == "dropped":
            out.append(tail.lstrip("\n"))
            continue
        fact = apply_fact_corrections(fact.rstrip() + "\n", name, corrections.get(name, []))
        head, _, rest = fact.partition("\n")
        out.append(f"{head}\n\n- Verdict: {verdict}\n{rest.strip(chr(10))}\n{tail or chr(10)}")
    unknown = sorted((set(verdicts) | set(corrections)) - seen)
    if unknown:
        raise ValueError(f"verification.md names facts the fact sheet lacks: {', '.join(unknown)}")
    sheet = apply_section_corrections(apply_model_check("".join(out), verification), verification)
    if items is not None:
        check_model_lines(sheet, items)
        if RAW_READING.search(part(sheet, "Model check")):
            raise ValueError(
                "the Model check still holds the research drafts' readings; write '## Model check' in "
                "verification.md, one line per item",
            )
    return sheet


def starting_state(date: str) -> tuple[Path, Path]:
    """The model and state table as the week began: phase C's `_before` copies once it has run, else the current."""
    run, state = runs_folder() / date, runs_folder().parent
    model, table = (
        before if (before := run / f"{name}_before.md").is_file() else state / f"{name}.md"
        for name in ("current_model", "state_table")
    )
    return model, table


def model_items(date: str) -> list[str] | None:
    """The items the week's research tested, from the pre-update copies when phase C has run; None without files."""
    model, table = starting_state(date)
    if not model.is_file() or not table.is_file():
        return None
    return tracked_items(model.read_text(encoding="utf-8"), table.read_text(encoding="utf-8"))


def write_verified(date: str) -> Path:
    run = runs_folder() / date
    sheet = (run / "fact_sheet.md").read_text(encoding="utf-8")
    verification = (run / "verification.md").read_text(encoding="utf-8")
    text = build(sheet, verification, model_items(date))
    path = verified_path(date)
    path.write_text(text, encoding="utf-8")
    return path
