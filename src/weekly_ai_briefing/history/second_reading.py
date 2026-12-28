"""A second reader's check of the evidence ledger, on a sample whose first judgments are hidden.

`sample` draws facts that name or were linked to a claim, two thirds of them recorded in the ledger and one third left
out of it, without saying which. The reader judges each and writes state/evidence/second_readings/<name>.jsonl, one
{"claim", "fact", "stance", "weight", "reason"} to a line, the stance being "none" for a fact that is no evidence.
`disagreements` compares that with the ledger. The draw depends only on the name and the ledger, so it can be repeated.
"""

import json
import random
import re
import sqlite3
from pathlib import Path
from typing import NamedTuple

from weekly_ai_briefing.config import EVIDENCE_FOLDER
from weekly_ai_briefing.generation.verified_facts import blocks, part
from weekly_ai_briefing.history.evidence import STANCES, TEST_LEG, WEIGHTS, Entry, LeftOut

NONE = "none"
LEFT_OUT_SHARE = 3  # one fact in three of a sample was left out of the ledger
KEY_SHARE = 2 / 3  # of the recorded facts, those that read a claim's test or weigh most, where mistakes cost most


class Unit(NamedTuple):
    """One fact as judged against one claim."""

    claim: str
    fact: str  # 2026-12-26/F-49


class Reading(NamedTuple):
    unit: Unit
    stance: str
    weight: str
    reason: str


def recorded_units(entries: list[Entry]) -> dict[Unit, list[Entry]]:
    """The entries of each fact, for the facts of a run; superseded entries and edition passages are not judged."""
    replaced = {name for entry in entries for name in entry.supersedes}
    found: dict[Unit, list[Entry]] = {}
    for entry in entries:
        if entry.item.startswith("F-") and entry.id not in replaced:
            found.setdefault(Unit(claim=entry.claim, fact=f"{entry.seen}/{entry.item}"), []).append(entry)
    return found


def draw(name: str, entries: list[Entry], left_out: list[LeftOut], count: int) -> list[Unit]:
    """The sample for a date such as 2026-12-26 or a claim such as M-08, in random order.

    Two thirds of the recorded places go to facts that read a test or have strong weight.
    """
    recorded = recorded_units(entries)
    passed_over = {Unit(claim=left.claim, fact=f"{left.date}/{left.ref}") for left in left_out} - recorded.keys()

    def wanted(units: set[Unit]) -> list[Unit]:
        return sorted(unit for unit in units if name in (unit.claim, unit.fact.partition("/")[0]))

    chooser = random.Random(name)
    left_pool, recorded_pool = wanted(passed_over), wanted(set(recorded))
    left = chooser.sample(left_pool, min(len(left_pool), count // LEFT_OUT_SHARE))
    key_pool = [
        unit for unit in recorded_pool if any(e.leg == TEST_LEG or e.weight == "strong" for e in recorded[unit])
    ]
    other_pool = [unit for unit in recorded_pool if unit not in key_pool]
    places = count - len(left)
    keys = min(len(key_pool), max(int(places * KEY_SHARE), places - len(other_pool)))
    chosen = left + chooser.sample(key_pool, keys) + chooser.sample(other_pool, min(len(other_pool), places - keys))
    chooser.shuffle(chosen)
    return chosen


def sheet(connection: sqlite3.Connection, units: list[Unit], model: str, legs: dict[str, dict[str, str]]) -> str:
    """What the reader sees: each claim's wording, test and legs, then its sampled facts, with no first judgment."""
    claims = {heading.split(" ", 1)[0]: body for heading, body in blocks(part(model, "Claims")).items()}
    lines = []
    for claim in sorted({unit.claim for unit in units}):
        wording = re.findall(r"^- (?:Claim|Would be wrong if): .*$", claims.get(claim, ""), re.MULTILINE)
        lines += [f"## {claim}", "", *wording, "- Legs:"]
        lines += [f"  - {leg}: {description}" for leg, description in legs[claim].items()]
        lines.append("")
        for unit in units:
            if unit.claim != claim:
                continue
            date, _, fact = unit.fact.partition("/")
            row = connection.execute(
                "SELECT label, fact, detail, note, source FROM facts WHERE date = ? AND id = ?",
                (date, fact),
            ).fetchone()
            label, text, detail, note, source = row
            lines += [f"### {claim} {unit.fact} {label}", "", f"- Fact: {text}", f"- Detail: {detail}"]
            if note:
                lines.append(f"- Verdict (its corrections override the text above): {note}")
            lines += [f"- Source: {source}", ""]
    return "\n".join(lines)


def read_readings(name: str, folder: Path = EVIDENCE_FOLDER) -> list[Reading]:
    path = folder / "second_readings" / f"{name}.jsonl"
    found = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        values = json.loads(line)
        reading = Reading(
            unit=Unit(claim=values["claim"], fact=values["fact"]),
            stance=values["stance"],
            weight=values.get("weight", ""),
            reason=values["reason"],
        )
        if reading.stance != NONE and (reading.stance not in STANCES or reading.weight not in WEIGHTS):
            raise ValueError(f"{path.name} line {number}: stance {reading.stance!r}, weight {reading.weight!r}")
        found.append(reading)
    return found


def differs(reading: Reading, entries: list[Entry]) -> bool:
    """Whether the two judgments really differ; weak evidence against no evidence is a borderline case, not one."""
    if not entries:
        return reading.stance != NONE and reading.weight != "weak"
    if reading.stance == NONE:
        return any(entry.weight != "weak" for entry in entries)
    stances = {entry.stance for entry in entries}
    if {"supports", "contradicts"} <= stances:
        stances.add("mixed")  # the reader gives one verdict on a fact the ledger records leg by leg
    if reading.stance not in stances:
        return True
    best = min(WEIGHTS.index(entry.weight) for entry in entries)
    return abs(WEIGHTS.index(reading.weight) - best) > 1


def disagreements(readings: list[Reading], entries: list[Entry]) -> list[str]:
    """One line for each fact the two readers judged differently."""
    recorded = recorded_units(entries)
    lines = []
    for reading in readings:
        first = recorded.get(reading.unit, [])
        if differs(reading=reading, entries=first):
            ledger = "; ".join(f"{entry.leg} {entry.stance} {entry.weight}" for entry in first) or "left out"
            second = f"{reading.stance} {reading.weight}".strip()
            lines.append(
                f"{reading.unit.claim} {reading.unit.fact}: ledger: {ledger}; second: {second}: {reading.reason}",
            )
    return lines
