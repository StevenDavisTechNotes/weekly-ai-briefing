import json
from collections.abc import Callable
from pathlib import Path

import pytest
from conftest import DATE, draft, fact

from weekly_ai_briefing.generation.verified_facts import part
from weekly_ai_briefing.harness import drafts as d
from weekly_ai_briefing.harness import merging as m

SevenDrafts = Callable[..., Path]


def test_facts_are_renumbered_and_references_follow(seven_drafts: SevenDrafts) -> None:
    folder = seven_drafts(
        D2=draft(
            fact("D2-01"),
            fact("D2-02", Consequence="as D1-01 and D2-01 show, unlike D3-01"),
            checks="- M-01: D2-02 against.",
            limits="- D2-01 rests on one source.",
        ),
    )
    (folder / "duplicates.json").write_text(json.dumps({"D2-01": "D1-01", "D3-01": None}), encoding="utf-8")
    path, merged = m.write_merged(DATE)
    text = path.read_text(encoding="utf-8")
    assert (merged.facts, merged.left_out) == (6, 2)
    assert [fact.id for fact in d.parse_facts(text)] == [f"F-{n:02d}" for n in range(1, 7)]
    assert "- Consequence: as F-01 and F-01 show, unlike a dropped draft fact" in text
    assert "[D2] M-01: F-02 against." in part(text, "Model check")
    assert "- F-01 rests on one source." in part(text, "Research limits")
    assert "Window: 2026-11-21 to 2026-11-27." in text


def test_the_merged_sheet_lacks_only_the_leads_own_sections(seven_drafts: SevenDrafts) -> None:
    seven_drafts()
    path, _ = m.write_merged(DATE)
    assert d.check_sheet(path=path, date=DATE).problems == [
        "section '## Linked chains' is missing or empty",
        "section '## Coverage check' is missing or empty",
    ]


def test_lines_about_no_single_item_are_kept_and_untested_items_named(seven_drafts: SevenDrafts) -> None:
    checks = "- M-01 and M-02: both read.\n- Calendar: D1-01 is due."
    folder = seven_drafts(**{f"D{n}": draft(fact(f"D{n}-01"), checks=checks) for n in range(1, 8)})
    path, merged = m.write_merged(DATE)
    assert merged.untested == ["W-01", "Memory prices"]
    assert (folder / "unplaced_notes.md").read_text(encoding="utf-8").startswith("- [D1] Calendar: F-01 is due.\n")
    assert part(path.read_text(encoding="utf-8"), "Model check").count("both read") == 14


@pytest.mark.parametrize(
    ("duplicates", "message"),
    [
        ({"D1-01": "D2-09"}, "no draft has: D2-09"),
        ({"D1-01": "D2-01", "D2-01": "D1-01"}, "circle"),
    ],
)
def test_a_wrong_duplicates_file_stops_the_merge(
    seven_drafts: SevenDrafts,
    duplicates: dict[str, str],
    message: str,
) -> None:
    folder = seven_drafts()
    (folder / "duplicates.json").write_text(json.dumps(duplicates), encoding="utf-8")
    with pytest.raises(ValueError, match=message):
        m.write_merged(DATE)
    assert not d.sheet_path(DATE).exists()


def test_a_missing_draft_or_an_existing_sheet_stops_the_merge(seven_drafts: SevenDrafts) -> None:
    folder = seven_drafts()
    d.sheet_path(DATE).write_text("edited by the lead", encoding="utf-8")
    with pytest.raises(ValueError, match="--force"):
        m.write_merged(DATE)
    assert d.sheet_path(DATE).read_text(encoding="utf-8") == "edited by the lead"
    (folder / "D4.md").unlink()
    with pytest.raises(FileNotFoundError, match="D4.md"):
        m.write_merged(DATE, force=True)
