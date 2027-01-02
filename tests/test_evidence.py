import json
import subprocess
from dataclasses import replace
from pathlib import Path

import pytest

from weekly_ai_briefing.history import evidence as e
from weekly_ai_briefing.history import facts as f

LEGS = {"M-01": {"banks": "Banks decide.", "volumes": "Volumes stay small."}}


def entry(date: str, ref: str, **changes: str) -> e.Entry:
    values = {
        "claim": "M-01",
        "leg": "banks",
        "stance": "supports",
        "weight": "moderate",
        "event": f"event-{date}-{ref.lower()}",
        "text": f"Text of {ref}.",
        "source": "https://example.org",
    } | changes
    return e.parse_line(date=date, line=json.dumps(values | {"ref": ref}))


def items(*entries: e.Entry) -> list[e.Item]:
    return [e.Item(shown=found, reports=1, first=found.date) for found in entries]


def refs(chosen: list[e.Item]) -> set[str]:
    return {item.shown.ref for item in chosen}


@pytest.fixture
def ledger(tmp_path: Path) -> Path:
    folder = tmp_path / "evidence"
    folder.mkdir()
    (folder / "legs.json").write_text(json.dumps(LEGS), encoding="utf-8")
    return folder


def write(folder: Path, *entries: e.Entry) -> None:
    for found in entries:
        values = {name: getattr(found, name) for name in e.REQUIRED}
        if found.supersedes:
            values["supersedes"] = list(found.supersedes)
        with (folder / f"{found.date}.jsonl").open("a", encoding="utf-8") as file:
            file.write(json.dumps(values) + "\n")


def test_a_burst_of_new_headlines_does_not_push_out_old_or_contrary_evidence() -> None:
    burst = [entry("2026-12-26", f"F-{n:02d}", weight="strong") for n in range(1, 40)]
    old = entry("2026-03-07", "F-90", weight="weak")
    contrary = entry("2026-05-02", "F-91", stance="contradicts", weight="weak")
    other_leg = entry("2026-06-06", "F-92", leg="volumes", weight="weak")
    chosen = e.choose(items=items(*burst, old, contrary, other_leg), limit=9)
    assert len(chosen) == 9
    assert {"F-90", "F-91", "F-92"} <= refs(chosen)


def test_contrary_evidence_has_a_third_of_the_places_and_can_take_spare_ones() -> None:
    contrary = [entry("2026-05-02", f"F-{n:02d}", stance="contradicts") for n in range(1, 9)]
    support = [entry("2026-05-02", f"F-{n}", weight="strong") for n in range(10, 30)]
    chosen = e.choose(items=items(*contrary, *support), limit=9)
    assert sum(item.shown.stance == "contradicts" for item in chosen) >= 3
    assert len(e.choose(items=items(*contrary), limit=9)) == 8


def test_a_leg_with_much_evidence_does_not_crowd_out_another() -> None:
    banks = [entry("2026-12-26", f"F-{n:02d}", weight="strong") for n in range(1, 21)]
    volumes = [entry("2026-12-26", f"F-{n}", leg="volumes", weight="weak") for n in range(30, 40)]
    chosen = e.choose(items=items(*banks, *volumes), limit=10)
    assert sum(item.shown.leg == "volumes" for item in chosen) == 5


def test_reports_of_one_event_count_once_and_superseded_entries_not_at_all(ledger: Path, tmp_path: Path) -> None:
    write(
        ledger,
        entry("2026-10-03", "E-01", event="ruling", weight="strong", text="First report."),
        entry("2026-10-10", "E-01", event="ruling", weight="weak", text="Repeat."),
        entry("2026-10-10", "E-02", event="ruling", stance="contradicts", text="Dissent."),
        entry("2026-10-10", "E-03", event="wrong", text="Wrong."),
        replace(entry("2026-10-17", "E-01", event="right"), supersedes=("M-01/2026-10-10/E-03/banks",)),
    )
    index = e.open_index(db_path=tmp_path / "h.sqlite", folder=ledger, runs=tmp_path / "runs")
    found = {(item.shown.text, item.reports, item.first) for item in e.items_of(index, "M-01")}
    assert found == {
        ("First report.", 2, "2026-10-03"),
        ("Dissent.", 1, "2026-10-10"),
        ("Text of E-01.", 1, "2026-10-17"),
    }
    text = e.dossier(index, claim="M-01", legs=LEGS["M-01"], limit=10)
    assert "| banks | 2 | 1 | 0 |" in text
    assert "2 reports since 2026-10-03" in text and "Wrong." not in text
    assert text.index("Dissent.") < text.index("First report.")
    assert "## volumes: Volumes stay small.\n\n- No support recorded." in text


@pytest.mark.parametrize(
    ("changes", "message"),
    [
        ({"leg": "other"}, "has no leg 'other'"),
        ({"claim": "M-09"}, "has no claim M-09"),
        ({"stance": "neutral"}, "stance 'neutral'"),
        ({"weight": "huge"}, "weight 'huge'"),
        ({"event": "Two Words"}, "event 'Two Words'"),
        ({"ref": "F-02"}, "not a usable fact"),
        ({"ref": "Forter"}, "not F-nn or E-nn"),
    ],
)
def test_each_wrong_field_is_named(changes: dict[str, str], message: str) -> None:
    wrong = entry("2026-12-26", changes.get("ref", "F-01"), **{k: v for k, v in changes.items() if k != "ref"})
    (problem,) = e.check(entries=[wrong], legs=LEGS, run_facts=[("2026-12-26", "F-01"), ("2026-12-19", "F-02")])
    assert message in problem


def test_one_fact_may_bear_on_two_legs_in_opposite_ways() -> None:
    one = entry("2026-12-26", "E-01")
    other = entry("2026-12-26", "E-01", leg="volumes", stance="contradicts")
    assert e.check(entries=[one, other], legs=LEGS, run_facts=[]) == []


def test_repeated_entries_and_unknown_supersedes_are_problems() -> None:
    once = entry("2026-12-26", "E-01")
    lost = replace(entry("2026-12-26", "E-02"), supersedes=("M-01/2026-01-01/E-09/banks",))
    problems = e.check(entries=[once, once, lost], legs=LEGS, run_facts=[])
    assert problems == [
        "M-01/2026-12-26/E-01/banks: recorded 2 times",
        "M-01/2026-12-26/E-02/banks: supersedes M-01/2026-01-01/E-09/banks, which does not exist",
    ]


def test_an_entry_is_replaced_by_a_later_one_for_the_same_fact_and_leg(ledger: Path, tmp_path: Path) -> None:
    first = "M-01/2026-12-26/E-01/banks"
    write(
        ledger,
        entry("2026-12-26", "E-01", text="Wrong."),
        replace(entry("2026-12-26", "E-01", text="Still wrong."), supersedes=(first,)),
        replace(entry("2026-12-26", "E-01", text="Right."), supersedes=(f"{first}/2",)),
    )
    entries = e.read_ledger(ledger)
    assert [found.id for found in entries] == [first, f"{first}/2", f"{first}/3"]
    assert e.check(entries=entries, legs=LEGS, run_facts=[]) == []
    index = e.open_index(db_path=tmp_path / "h.sqlite", folder=ledger, runs=tmp_path / "runs")
    assert [(item.shown.text, item.reports) for item in e.items_of(index, "M-01")] == [("Right.", 1)]


def test_a_repeat_that_replaces_nothing_is_still_a_duplicate(ledger: Path) -> None:
    write(ledger, entry("2026-12-26", "E-01"), entry("2026-12-26", "E-01", text="Again."))
    problems = e.check(entries=e.read_ledger(ledger), legs=LEGS, run_facts=[])
    assert problems == ["M-01/2026-12-26/E-01/banks: recorded 2 times"]


def test_a_malformed_line_is_named(ledger: Path) -> None:
    (ledger / "2026-12-26.jsonl").write_text('{"claim": "M-01"}\n', encoding="utf-8")
    with pytest.raises(ValueError, match="2026-12-26.jsonl line 1: missing: ref"):
        e.read_ledger(ledger)


def test_committed_lines_may_be_added_to_but_not_changed(ledger: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(ledger.parent)
    write(ledger, entry("2026-12-19", "E-01"))
    identity = ["-c", "user.name=t", "-c", "user.email=t@example.org", "-c", "core.autocrlf=false"]
    for command in (["init", "-q"], ["add", "."], ["commit", "-q", "--no-verify", "-m", "x"]):
        subprocess.run(["git", *identity, *command], check=True, capture_output=True)
    folder = Path("evidence")
    write(ledger, entry("2026-12-19", "E-02"), entry("2026-12-26", "E-01"))
    assert e.removed_lines(folder) == []
    path = ledger / "2026-12-19.jsonl"
    path.write_text(path.read_text(encoding="utf-8").replace("Text of E-01", "Softer text"), encoding="utf-8")
    (problem,) = e.removed_lines(folder)
    assert problem.startswith("2026-12-19.jsonl: 1 committed line(s)")


SHEET = """## Facts

### F-01 [Enterprise] Banks bar agents

- Fact: A bank barred shopping agents.
- Figures: 11 of 22 agreements.
- Source: Bank, 2026-12-19, https://example.org/terms.
- Bears on: M-01; M-03 (controls)

### F-02 [Economic] Toll roads

- Fact: Robots paid tolls with customer logins.
- Bears on: new

### F-03 [Economic] Noise

- Fact: Nothing about agents.

## Model check
"""
VERIFICATION = "## Verdicts\n\n- F-01: confirmed. Read.\n- F-02: corrected. Two robots, not three.\n- F-03: dropped.\n"


def test_facts_are_found_by_word_and_filtered_by_claim(ledger: Path, tmp_path: Path) -> None:
    run = tmp_path / "runs" / "2026-12-19"
    run.mkdir(parents=True)
    (run / "fact_sheet.md").write_text(SHEET, encoding="utf-8")
    (run / "verification.md").write_text(VERIFICATION, encoding="utf-8")
    write(ledger, entry("2026-12-19", "F-02"))
    index = e.open_index(db_path=tmp_path / "h.sqlite", folder=ledger, runs=tmp_path / "runs")
    (bank,) = f.search(index, "shopping agent")
    assert (bank.claims, bank.source, bank.note) == ("M-01 M-03", "https://example.org/terms", "")
    (toll,) = f.search(index, "toll")
    assert toll.note == "corrected. Two robots, not three."
    assert f.search(index, "nothing") == []
    assert f.search(index, "high-risk") == []
    assert f.search(index, "bank OR toll", outside="M-01") == []
    assert [found.id for found in f.search(index, "bank OR toll", outside="M-03")] == ["F-02"]
    with pytest.raises(ValueError, match="cannot search"):
        f.search(index, '"unclosed')


@pytest.mark.parametrize(
    ("query", "quoted"),
    [
        ("P-256", '"P-256"'),
        ("post-quantum* AND NIST", '"post-quantum"* AND NIST'),
        ("(fail-closed OR bank)", '("fail-closed" OR bank)'),
        ('"post-quantum schedule"', '"post-quantum schedule"'),
        ("label:toll", "label:toll"),
    ],
)
def test_words_with_a_mark_inside_are_quoted(query: str, quoted: str) -> None:
    assert f.quoted_words(query) == quoted


def test_verified_facts_replace_the_sheet_when_a_run_has_them(tmp_path: Path) -> None:
    (tmp_path / "fact_sheet.md").write_text(SHEET, encoding="utf-8")
    (tmp_path / "verification.md").write_text(VERIFICATION, encoding="utf-8")
    applied = SHEET.replace("- Fact: Robots paid", "- Verdict: corrected\n- Fact: Two robots paid")
    (tmp_path / "verified_facts.md").write_text(applied, encoding="utf-8")
    toll = f.read_run(tmp_path)[1]
    assert toll.fact.startswith("Two robots") and toll.note == ""


def test_every_named_fact_is_recorded_or_left_out_with_a_reason() -> None:
    named = [("2026-12-26", "F-01", "M-01"), ("2026-12-26", "F-02", "M-01 M-09"), ("2026-12-26", "F-03", "M-01")]
    left = e.LeftOut(date="2026-12-26", claim="M-01", ref="F-02", reason="topic only")
    later = entry("2026-12-26", "F-01")
    assert e.coverage_problems(entries=[later], left_out=[left], named=named, legs=LEGS) == [
        "2026-12-26 M-01: neither recorded nor left out: F-03",
    ]


def test_an_old_fact_linked_later_counts_from_its_own_edition(ledger: Path, tmp_path: Path) -> None:
    linked = entry("2026-12-26", "2026-05-02/F-07", event="toll")
    assert e.check(entries=[linked], legs=LEGS, run_facts=[("2026-05-02", "F-07")]) == []
    assert "not a usable fact" in e.check(entries=[linked], legs=LEGS, run_facts=[("2026-12-26", "F-07")])[0]
    assert e.coverage_problems([linked], left_out=[], named=[("2026-05-02", "F-07", "M-01")], legs=LEGS) == []
    write(ledger, linked)
    index = e.open_index(db_path=tmp_path / "h.sqlite", folder=ledger, runs=tmp_path / "runs")
    assert [item.month for item in e.items_of(index, "M-01")] == ["2026-05"]


def test_test_readings_are_shown_apart_whatever_their_weight(ledger: Path, tmp_path: Path) -> None:
    reading = entry("2026-12-26", "E-02", leg="test", weight="weak", text="No bank stated support.")
    write(ledger, entry("2026-12-26", "E-01"), reading)
    assert e.check(entries=e.read_ledger(ledger), legs=LEGS, run_facts=[]) == []
    index = e.open_index(db_path=tmp_path / "h.sqlite", folder=ledger, runs=tmp_path / "runs")
    text = e.dossier(index, claim="M-01", legs=LEGS["M-01"], limit=1)
    assert "No bank stated support. (2026-12-26 E-02) It supports the claim." in text
    assert "1 items, 1 shown" in text


def test_leaving_a_fact_out_later_withdraws_its_entry(ledger: Path, tmp_path: Path) -> None:
    write(ledger, entry("2026-12-19", "E-01"), entry("2026-12-19", "E-02"))
    (ledger / "left_out").mkdir()
    withdrawn = {"claim": "M-01", "ref": "E-01", "reason": "wrong", "supersedes": ["M-01/2026-12-19/E-01/banks"]}
    (ledger / "left_out" / "2026-12-26.jsonl").write_text(json.dumps(withdrawn) + "\n", encoding="utf-8")
    index = e.open_index(db_path=tmp_path / "h.sqlite", folder=ledger, runs=tmp_path / "runs")
    assert [item.shown.ref for item in e.items_of(index, "M-01")] == ["E-02"]


def test_an_old_reading_against_the_claim_is_not_hidden_by_newer_ones(ledger: Path, tmp_path: Path) -> None:
    against = entry("2026-10-03", "E-01", leg="test", stance="contradicts", text="A bank opened payments.")
    in_favor = [entry("2026-12-26", f"E-{n:02d}", leg="test") for n in range(2, 10)]
    write(ledger, against, entry("2026-12-26", "E-20"), *in_favor)
    index = e.open_index(db_path=tmp_path / "h.sqlite", folder=ledger, runs=tmp_path / "runs")
    text = e.dossier(index, claim="M-01", legs=LEGS["M-01"], limit=5)
    assert "A bank opened payments." in text
    assert "- 2 older readings in the claim's favor not shown." in text
