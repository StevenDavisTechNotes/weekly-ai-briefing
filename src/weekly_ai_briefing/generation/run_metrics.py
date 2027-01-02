"""Run metrics: one small file per edition, so research quality and cost can be followed week to week.

Counts come from the run's own files: facts per dimension, change types, source types, read types, sites and the
coverage check from the fact sheet; verdicts from the verification; spoken words from the edition. Minutes per phase
come from state/runs/<date>/phase_usage.json, which the API script writes, or which `--phase` adds to by hand for a run
in an agent harness. For a run in omp, web searches are counted by provider from omp's session files.

Run it as `uv run weekly-ai-briefing metrics`:
    metrics 2026-11-28                                                          # write metrics.md
    metrics 2026-11-28 --phase A --minutes 108
    metrics --history                                                           # one line per run
"""

import json
import re
from collections import Counter
from collections.abc import Sequence
from pathlib import Path
from typing import Any, TypedDict

from weekly_ai_briefing.config import MARKDOWN_FOLDER, OMP_HELPERS, PHASE_MODELS, STATE_FOLDER
from weekly_ai_briefing.edition.checks import spoken_words
from weekly_ai_briefing.generation.search_counts import search_counts, search_line

DIMENSION_TAGS = (
    "AI Technology",
    "Quantum",
    "Enterprise",
    "Physical AI",
    "Human and Machine Agency",
    "Economic",
    "Financial Services",
)
VERDICTS = ("confirmed", "corrected", "unconfirmed", "dropped")
CHANGE_TYPES = ("new trend", "acceleration", "deceleration", "reversal", "level only")
SOURCE_TYPES = ("primary", "wire or trade", "analyst", "secondhand")
SOURCE_TYPE_PREFIXES = (
    ("primary", "primary"),
    ("wire or trade", "wire or trade"),
    ("wire", "wire or trade"),
    ("trade", "wire or trade"),
    ("analyst", "analyst"),
    ("secondhand", "secondhand"),
)
READ_TYPES = ("full document", "passages only", "excerpt only", "not read")
COVERAGE_STATUSES = ("found", "added", "unconfirmed")
SOURCE_URL = re.compile(r"https?://(?:www\.)?([^/\s)>\],;]+)")
COVERAGE_LINE = re.compile(r"^- .*: (found|added|unconfirmed)\b", re.MULTILINE)

FACT = re.compile(r"^### F-\d+(?: \[(?P<tag>[^\]]+)\])?", re.MULTILINE)
VERDICT = re.compile(rf"^- F-\d+: (?P<verdict>{'|'.join(VERDICTS)})\b", re.MULTILINE)


def runs_folder() -> Path:
    return STATE_FOLDER / "runs"


def usage_path(date: str) -> Path:
    return runs_folder() / date / "phase_usage.json"


class PhaseUsage(TypedDict, total=False):
    minutes: float
    model: str


def load_usage(date: str) -> dict[str, PhaseUsage]:
    path = usage_path(date)
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}


def record_usage(
    date: str,
    phase: str,
    minutes: float,
    omp_helpers: bool = False,
) -> None:
    """Adds one phase's minutes to the run's usage file, adding to any earlier figures.

    The phase's model is the one config.PHASE_MODELS assigns it, with its effort (such as claude-haiku-5-5:high).
    With `omp_helpers`, for a phase run in the harness, the models of its config.OMP_HELPERS follow it.
    """
    usage = load_usage(date)
    entry = usage.setdefault(phase, {})
    entry["minutes"] = round(entry.get("minutes", 0) + minutes, 1)
    model, effort = PHASE_MODELS[phase]
    helpers = (
        [f"{m}:{e} {label}" for label, _, m, e in OMP_HELPERS if label.startswith(f"{phase} ")] if omp_helpers else []
    )
    entry["model"] = ", ".join([f"{model}:{effort}", *helpers])
    path = usage_path(date)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(usage, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def field_values(fact_sheet: str, name: str) -> list[str]:
    return [value.strip().lower() for value in re.findall(rf"^- {name}: (.*)$", fact_sheet, re.MULTILINE)]


def first_match(value: str, options: Sequence[str]) -> str:
    return next((option for option in options if value.startswith(option)), "other")


def source_type_of(value: str) -> str:
    """The source type a field value starts with; "wire" and "trade" alone count as "wire or trade"."""
    return next((label for prefix, label in SOURCE_TYPE_PREFIXES if value.startswith(prefix)), "other")


def site_counts(fact_sheet: str) -> Counter[str]:
    """Facts per site, by the host of the first URL in each fact's Source field."""
    hosts = (SOURCE_URL.search(value) for value in field_values(fact_sheet, "Source"))
    return Counter(match[1] for match in hosts if match)


def coverage_counts(fact_sheet: str) -> Counter[str]:
    """Lines of the "Coverage check" section by their status: found, added or unconfirmed."""
    section = re.search(r"^## Coverage check\n(.*?)(?=^## |\Z)", fact_sheet, re.MULTILINE | re.DOTALL)
    return Counter(match[1] for match in COVERAGE_LINE.finditer(section[1])) if section else Counter()


def dimension_of(tag: str) -> str:
    return next((name for name in DIMENSION_TAGS if tag.lower().startswith(name.lower())), tag)


def label_only_corrections(verification: str) -> tuple[int, int]:
    """Of the corrected facts, how many changed only their Read or Source type field, and how many there are."""
    # Imported here because verified_facts imports this module.
    from weekly_ai_briefing.generation.verified_facts import fact_corrections

    corrected = fact_corrections(verification).values()
    return sum({name for name, _ in fields} <= {"Read", "Source type"} for fields in corrected), len(corrected)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def metrics(date: str, corrected: bool = True) -> dict[str, Any]:
    """Counts from the run's files. Facts are described as corrected once verified_facts.md exists.

    `corrected=False` describes the fact sheet as research wrote it, which is what verification is given.
    """
    run = runs_folder() / date
    fact_sheet = read_text(run / "fact_sheet.md")
    counted = (read_text(run / "verified_facts.md") if corrected else "") or fact_sheet
    verification = read_text(run / "verification.md")
    edition = MARKDOWN_FOLDER / f"{date}-claude.md"
    tags = [match["tag"] or "untagged" for match in FACT.finditer(counted)]
    reads = field_values(counted, "Read")
    return {
        "facts": len(FACT.findall(fact_sheet)),
        "kept": len(tags),
        "label_only": label_only_corrections(verification),
        "dimensions": Counter(dimension_of(tag) for tag in tags),
        "verdicts": Counter(match["verdict"] for match in VERDICT.finditer(verification)),
        "change_types": Counter(first_match(value, CHANGE_TYPES) for value in field_values(counted, "Change type")),
        "source_types": Counter(source_type_of(value) for value in field_values(counted, "Source type")),
        "read_types": Counter(first_match(value, READ_TYPES) for value in reads),
        "sites": site_counts(counted),
        "coverage": coverage_counts(counted),
        "full_reads": sum(1 for value in reads if value.startswith("full")),
        "spoken_words": spoken_words(edition.read_text(encoding="utf-8")) if edition.is_file() else None,
        "usage": load_usage(date),
        "searches": search_counts(date),
    }


def counts(counter: Counter[str], order: Sequence[str]) -> str:
    keys = [key for key in order if key in counter] + sorted(key for key in counter if key not in order)
    return ", ".join(f"{key} {counter[key]}" for key in keys) or "none"


def count_lines(m: dict[str, Any]) -> list[str]:
    """The whole-sheet counts as bullet lines, for metrics.md and for verification."""
    big_sites = ", ".join(f"{site} {n}" for site, n in m["sites"].most_common() if n * 10 > m["kept"]) or "none"
    return [
        f"- Change types: {counts(m['change_types'], CHANGE_TYPES)}.",
        f"- Source types: {counts(m['source_types'], SOURCE_TYPES)}.",
        f"- Read: {counts(m['read_types'], READ_TYPES)}.",
        f"- Sources over a tenth of the facts: {big_sites}.",
        f"- Coverage check: {counts(m['coverage'], COVERAGE_STATUSES)}.",
    ]


def sheet_counts(date: str) -> str:
    return "\n".join(count_lines(metrics(date, corrected=False)))


def format_metrics(date: str, m: dict[str, Any]) -> str:
    found = f"{m['facts']}" if m["kept"] == m["facts"] else f"{m['facts']} found, {m['kept']} kept"
    label_only, corrected = m["label_only"]
    lines = [
        "# Run metrics",
        "",
        f"Edition: {date}.",
        "",
        f"- Facts: {found}, of which {m['full_reads']} read in full.",
        f"- By dimension: {counts(m['dimensions'], DIMENSION_TAGS)}.",
        f"- Verdicts: {counts(m['verdicts'], VERDICTS)}.",
        *([f"- Corrected only in Read or Source type: {label_only} of {corrected}."] if corrected else []),
        *count_lines(m),
        f"- Spoken words in the edition: {m['spoken_words']:,}."
        if m["spoken_words"] is not None
        else "- Spoken words in the edition: not written yet.",
        *([search_line(m["searches"])] if m["searches"] else []),
    ]
    if m["usage"]:
        lines += ["", "| Phase | Minutes | Model |", "|---|---|---|"]
        for phase, entry in sorted(m["usage"].items()):
            minutes = f"{entry['minutes']:,.0f}" if entry.get("minutes") is not None else ""
            lines.append(f"| {phase} | {minutes} | {entry.get('model', '')} |")
    return "\n".join(lines) + "\n"


def write_metrics(date: str) -> Path:
    path = runs_folder() / date / "metrics.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(format_metrics(date, metrics(date)), encoding="utf-8")
    return path


def history() -> str:
    """One line per run with a fact sheet, oldest first."""
    rows = [
        "| Edition | Facts | Confirmed | Corrected | Unconfirmed | Dropped | Words | Minutes |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for run in sorted(path for path in runs_folder().iterdir() if (path / "fact_sheet.md").is_file()):
        m = metrics(run.name)
        minutes = sum(entry.get("minutes", 0) for entry in m["usage"].values())
        words = f"{m['spoken_words']:,}" if m["spoken_words"] is not None else ""
        verdicts = " | ".join(str(m["verdicts"][verdict]) for verdict in VERDICTS)
        rows.append(f"| {run.name} | {m['facts']} | {verdicts} | {words} | {minutes:,.0f} |")
    return "\n".join(rows) + "\n"
