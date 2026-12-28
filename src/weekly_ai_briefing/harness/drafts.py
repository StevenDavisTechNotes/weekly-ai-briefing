"""Reads and checks the research drafts of phase A's workers, and the fact sheet the lead makes of them.

A worker session can stop early and still look finished, so a draft is judged by what is in it: its sections, the
format of every fact, and a model-check line for each claim that bears on its dimension. The seven drafts together must
have a line for every claim, state-table row and watching item.

Run it as `uv run weekly-ai-briefing check-draft <date> [FILE ...]`; without files it checks all seven drafts together.
"""

import re
from dataclasses import dataclass
from pathlib import Path

from weekly_ai_briefing.edition.checks import DIMENSIONS
from weekly_ai_briefing.generation.run_metrics import CHANGE_TYPES, DIMENSION_TAGS, SOURCE_TYPES, runs_folder
from weekly_ai_briefing.generation.source_cache import CACHE_NAME, READ_STATUSES, cache_folder
from weekly_ai_briefing.generation.verified_facts import (
    SECTIONS,
    blocks,
    check_model_lines,
    field_spans,
    line_subjects,
    part,
    starting_state,
    tracked_items,
)
from weekly_ai_briefing.harness.checklist import ANY_WORKER, RESULT, entries, result_problems

FACT_FIELDS = (
    "Fact",
    "Figures",
    "Source text",
    "Source",
    "Source type",
    "Read",
    "Bears on",
    "Change type",
    "Expected vs. happened",
    "Consequence",
    "Inference",
)
DRAFT_SECTIONS = ("Facts", "Model check", "Research limits")
SHEET_SECTIONS = ("Facts", *SECTIONS)
DRAFT_FACT_FLOOR = 8  # per dimension; the phase A prompt lets a thin dimension stop short
DRAFT_FACT_LIMIT = 15
SHEET_FACT_LIMIT = 100
DRAFT_NAME = re.compile(r"D([1-7])\.md")
FACT_HEADING = re.compile(r"(?P<id>(?:F|D[1-7])-\d+) \[(?P<tag>[^\]]+)\] \S")
LABELLED_CHANGE = re.compile(rf"(?:{'|'.join(CHANGE_TYPES[:-1])}): \S")


@dataclass(frozen=True)
class DraftFact:
    """One `### <id> [Dimension] label` block."""

    heading: str
    body: str

    @property
    def id(self) -> str:
        return self.heading.split(" ", 1)[0]

    @property
    def names(self) -> list[str]:
        return [name for name, _, _ in field_spans(self.body)]

    def field(self, name: str) -> str:
        """The field's text without its name, or an empty string."""
        return next(
            (
                self.body[start:end].partition(":")[2].strip()
                for found, start, end in field_spans(self.body)
                if found == name
            ),
            "",
        )


@dataclass(frozen=True)
class Report:
    """Problems have to be fixed; notes are for the reader to judge."""

    problems: list[str]
    notes: list[str]


def drafts_folder(date: str) -> Path:
    return runs_folder() / date / "research_drafts"


def sheet_path(date: str) -> Path:
    return runs_folder() / date / "fact_sheet.md"


def clean(text: str) -> str:
    """The text without a byte-order mark, and without bold around the names that open list lines."""
    text = text.removeprefix("\ufeff").replace("\r\n", "\n")
    return re.sub(r"^- \*\*([^*\n]+?)(:?)\*\*(:?)", r"- \1\2\3", text, flags=re.MULTILINE)


def read_clean(path: Path) -> str:
    return clean(path.read_text(encoding="utf-8"))


def parse_facts(text: str) -> list[DraftFact]:
    pieces = re.split(r"^### (.+)$", part(text, "Facts"), flags=re.MULTILINE)
    return [
        DraftFact(heading=heading.strip(), body=body.strip() + "\n")
        for heading, body in zip(pieces[1::2], pieces[2::2], strict=True)
    ]


def state_texts(date: str) -> tuple[str, str]:
    """The model and state table as the week began, which is what research reads."""
    model, table = starting_state(date)
    return model.read_text(encoding="utf-8"), table.read_text(encoding="utf-8")


def assigned_items(number: int, model: str, table: str) -> tuple[list[str], list[str]]:
    """The claims, and the state-table rows, that bear on one dimension.

    A claim is assigned by its Dimensions field and a row by the claims it informs. Watching items name no dimension, so
    they are checked over all the drafts together.
    """
    tag = DIMENSION_TAGS[number - 1]
    claims = []
    for heading, body in blocks(part(model, "Claims")).items():
        dimensions = re.search(r"^- Dimensions: (.*)$", body, re.MULTILINE)
        if dimensions and tag in re.sub(r"\([^)]*\)", "", dimensions[1]):
            claims.append(heading.split(" ", 1)[0])
    rows = []
    for row, body in blocks(part(table, "Row definitions")).items():
        why = re.search(r"^- Why it is in the table: (.*)$", body, re.MULTILINE)
        if why and set(re.findall(r"M-\d+", why[1])) & set(claims):
            rows.append(row)
    return claims, rows


def model_lines(text: str, items: list[str]) -> list[tuple[str, list[str]]]:
    """Each line of the Model check part that opens a list item, with the tracked items it is about."""
    lines = [line for line in part(text, "Model check").splitlines() if line.startswith("- ")]
    # Workers quote row names; line_subjects expects them bare.
    return [(line, line_subjects(re.sub(r'^(- [^":]*)"([^"]+)"', r"\1\2", line), items)) for line in lines]


def fact_problems(fact: DraftFact, cache: Path) -> list[str]:
    """What breaks the fact format of the phase A prompt."""
    problems = []
    heading = FACT_HEADING.match(fact.heading)
    if heading is None:
        problems.append("heading is not '### <id> [Dimension] label'")
    elif heading["tag"] not in DIMENSION_TAGS:
        problems.append(f"[{heading['tag']}] is not a dimension tag")
    names = fact.names
    missing = [name for name in FACT_FIELDS if not fact.field(name)]
    extra = [name for name in dict.fromkeys(names) if name not in FACT_FIELDS]
    repeated = [name for name in dict.fromkeys(names) if names.count(name) > 1]
    for label, found in (("missing or empty", missing), ("unknown", extra), ("repeated", repeated)):
        if found:
            problems.append(f"{label} fields: {', '.join(found)}")
    if (source_type := fact.field("Source type")) and source_type not in SOURCE_TYPES:
        problems.append(f"Source type is {source_type[:40]!r}")
    change = fact.field("Change type")
    if change and change != "level only" and not LABELLED_CHANGE.match(change):
        problems.append(f"Change type {change[:40]!r} is not 'level only' or a label with its ': ' clause")
    if fact.field("Source") and "http" not in fact.field("Source"):
        problems.append("Source has no URL")
    return problems + read_problems(fact.field("Read"), cache)


def read_problems(read: str, cache: Path) -> list[str]:
    """What is wrong with a Read field; nothing for an empty one, which is reported as missing."""
    if not read:
        return []
    status = next((option for option in READ_STATUSES if read.startswith(option)), None)
    if status is None:
        return [f"Read must begin with one of: {', '.join(READ_STATUSES)}"]
    if status == "not read" or "cache automatic" in read:
        return []
    names = CACHE_NAME.findall(read.partition("cache ")[2].partition(";")[0])
    if not names:
        return ["Read names no cache file"]
    return [f"cache file {name} not found" for name in names if not (cache / name).is_file()]


def common_problems(text: str, sections: tuple[str, ...], cache: Path) -> list[str]:
    """Problems any draft or fact sheet can have: empty sections, repeated ids, badly formed facts."""
    problems = [f"section '## {name}' is missing or empty" for name in sections if not part(text, name).strip()]
    facts = parse_facts(text)
    ids = [fact.id for fact in facts]
    problems += [f"{name}: used for {ids.count(name)} facts" for name in dict.fromkeys(ids) if ids.count(name) > 1]
    for fact in facts:
        if found := fact_problems(fact=fact, cache=cache):
            problems.append(f"{fact.id}: {'; '.join(found)}")
    return problems


def check_draft(path: Path, date: str) -> Report:
    """Checks one worker's D<n>.md."""
    name = DRAFT_NAME.fullmatch(path.name)
    if name is None:
        raise ValueError(f"{path}: a draft is named D1.md to D7.md, for its dimension")
    number = int(name[1])
    text = read_clean(path)
    problems = common_problems(text=text, sections=DRAFT_SECTIONS, cache=cache_folder(date))
    facts = parse_facts(text)
    problems += [
        f"{fact.id}: ids here start with D{number}-" for fact in facts if not fact.id.startswith(f"D{number}-")
    ]
    problems += result_problems(draft=text, expected=entries(date=date, title=DIMENSIONS[number - 1]))
    model, table = state_texts(date)
    tested = {item for _, items in model_lines(text, tracked_items(model, table)) for item in items}
    claims, rows = assigned_items(number=number, model=model, table=table)
    if untested := [item for item in claims if item not in tested]:
        problems.append(f"Model check has no line for: {', '.join(untested)}")
    notes = []
    # Most rows bear on several dimensions, so one draft may leave a row to another; check_all_drafts finds a real gap.
    if untested := [item for item in rows if item not in tested]:
        notes.append(f"no Model check line for these rows: {', '.join(untested)}")
    if len(facts) > DRAFT_FACT_LIMIT:
        problems.append(f"{len(facts)} facts, over the limit of {DRAFT_FACT_LIMIT}: drop the least consequential")
    if len(facts) < DRAFT_FACT_FLOOR:
        notes.append(f"{len(facts)} facts, under the floor of {DRAFT_FACT_FLOOR}: Research limits must say why")
    return Report(problems=problems, notes=notes)


def check_sheet(path: Path, date: str) -> Report:
    """Checks the merged fact sheet."""
    text = read_clean(path)
    problems = common_problems(text=text, sections=SHEET_SECTIONS, cache=cache_folder(date))
    facts = parse_facts(text)
    problems += [f"{fact.id}: ids here start with F-" for fact in facts if not fact.id.startswith("F-")]
    try:
        check_model_lines(sheet=text, items=tracked_items(*state_texts(date)))
    except ValueError as error:
        problems.append(str(error))
    if len(facts) > SHEET_FACT_LIMIT:
        problems.append(f"{len(facts)} facts, over the limit of {SHEET_FACT_LIMIT}: cut the least consequential")
    return Report(problems=problems, notes=[])


def present_checklists(drafts: list[str]) -> list[str]:
    """The drafts' Checklist parts as the lines of one part."""
    return ["## Checklist", *(part(text, "Checklist") for text in drafts)]


def check_all_drafts(date: str) -> dict[str, Report]:
    """Checks the seven drafts, and that together they test every item of the model."""
    folder = drafts_folder(date)
    paths = [folder / f"D{number}.md" for number in range(1, len(DIMENSIONS) + 1)]
    reports = {
        path.name: check_draft(path=path, date=date)
        if path.is_file()
        else Report(problems=["the draft does not exist"], notes=[])
        for path in paths
    }
    items = tracked_items(*state_texts(date))
    present = [read_clean(path) for path in paths if path.is_file()]
    tested = {item for text in present for _, found in model_lines(text, items) for item in found}
    problems = []
    if untested := [item for item in items if item not in tested]:
        problems.append(f"no draft has a Model check line for: {', '.join(untested)}")
    problems += result_problems(draft="\n".join(present_checklists(present)), expected=entries(date, title=ANY_WORKER))
    if problems:
        reports["all drafts"] = Report(problems=problems, notes=[])
    return reports


def progress(date: str) -> list[str]:
    """One line for each dimension: how much its worker has written so far."""
    lines = []
    for number in range(1, len(DIMENSIONS) + 1):
        path = drafts_folder(date) / f"D{number}.md"
        text = read_clean(path) if path.is_file() else ""
        facts = len(parse_facts(text))
        results = len(RESULT.findall(part(text, "Checklist")))
        checks = sum(line.startswith("- ") for line in part(text, "Model check").splitlines())
        written = f"{facts} facts, {results} checklist results, {checks} model-check lines"
        lines.append(f"D{number}: {written if facts or results or checks else 'not started'}")
    return lines


def check_files(date: str, paths: list[Path]) -> dict[str, Report]:
    """A report for each file, or for all seven drafts when none is named."""
    if not paths:
        return check_all_drafts(date)
    return {
        path.name: (check_sheet if path.name == "fact_sheet.md" else check_draft)(path=path, date=date)
        for path in paths
    }
