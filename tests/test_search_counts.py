import json
from pathlib import Path
from typing import Any

import pytest

from weekly_ai_briefing.config import REPO_ROOT
from weekly_ai_briefing.generation import search_counts as s

DATE = "2026-11-28"


def search(provider: str, failures: bool = False, error: bool = False) -> dict[str, Any]:
    details: dict[str, Any] = {"response": {"provider": provider}}
    if failures:
        details["failures"] = [{"provider": "parallel"}]
    message = {"role": "toolResult", "toolName": "web_search", "isError": error, "details": details}
    return {"type": "message", "message": message}


@pytest.fixture
def sessions(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    monkeypatch.setattr(s, "OMP_SESSION_FOLDER", tmp_path)
    folder = tmp_path / f"--C--Src-{REPO_ROOT.name}--" / "session"
    folder.mkdir(parents=True)
    return folder


def write_session(folder: Path, name: str, agent: str, date: str, *entries: dict[str, Any]) -> None:
    init = {"type": "session_init", "agent": agent, "task": f"Phase A, edition date {date}."}
    text = "\n".join(json.dumps(entry) for entry in (init, *entries))
    (folder / f"{name}.jsonl").write_text(text, encoding="utf-8")


def test_searches_are_counted_by_the_provider_that_answered(sessions: Path):
    write_session(
        sessions,
        "worker",
        "briefing-a-research",
        DATE,
        search("parallel"),
        search("anthropic", failures=True),
        search("none", error=True),
    )
    write_session(sessions, "verifier", "briefing-b-verifier", DATE, search("parallel"))
    found = s.search_counts(DATE)
    assert found is not None
    assert s.search_line(found) == "- Web searches: 4; parallel 2, anthropic 1; after a fallback 1; failed 1."


def test_other_runs_and_other_agents_are_not_counted(sessions: Path):
    # Next week's task also names this edition, as the previous one.
    write_session(sessions, "next", "briefing-a-research", "2026-12-05", search("parallel"))
    write_session(sessions, "debrief", "briefing-e-debrief", DATE, search("parallel"))
    write_session(sessions, "other", "scout", DATE, search("parallel"))
    assert s.search_counts(DATE) is None
