"""Which provider answered each web search of a run in the omp agent harness, read from omp's session files.

omp falls back to another search provider without stopping the session, for example when the first one is rate-limited,
so the run's own files do not show it. The counts cover the subagents of phases A to D whose task names the edition
date; the debrief (phase E) runs after the metrics are written.
"""

import json
import re
from collections import Counter
from pathlib import Path
from typing import TypedDict

from weekly_ai_briefing.config import OMP_AGENTS, OMP_HELPERS, OMP_SESSION_FOLDER, REPO_ROOT

SEARCHING_AGENTS = frozenset(
    [agent for phase, agent in OMP_AGENTS.items() if phase != "E"] + [agent for _, agent, _, _ in OMP_HELPERS],
)


class SearchCounts(TypedDict):
    providers: Counter[str]  # provider that answered, over the searches that succeeded
    fallbacks: int  # answered only after an earlier provider failed
    failed: int  # no provider answered


def count_session(session: Path, date: str, totals: SearchCounts) -> None:
    """Adds one session file's searches, if it is a phase subagent's session for this edition."""
    ours = False
    with session.open(encoding="utf-8") as lines:
        for line in lines:
            entry = json.loads(line)
            if entry["type"] == "session_init":
                task = f"{entry.get('context') or ''}\n{entry.get('task') or ''}"
                ours = entry.get("agent") in SEARCHING_AGENTS and bool(
                    re.search(rf"edition date\W+{date}", task, re.IGNORECASE),
                )
                if not ours:
                    return
            elif ours and entry["type"] == "message":
                message = entry["message"]
                if message["role"] != "toolResult" or message.get("toolName") != "web_search":
                    continue
                details = message.get("details") or {}
                if message.get("isError") or details.get("error"):
                    totals["failed"] += 1
                    continue
                totals["providers"][details["response"]["provider"]] += 1
                totals["fallbacks"] += bool(details.get("failures"))


def search_counts(date: str) -> SearchCounts | None:
    """The run's searches, or None when omp's session files hold none, as for a run through the Claude API."""
    totals = SearchCounts(providers=Counter(), fallbacks=0, failed=0)
    # omp names a project's session folder after its path, ending in the folder's own name.
    for project in OMP_SESSION_FOLDER.glob(f"*-{REPO_ROOT.name}--"):
        for session in project.rglob("*.jsonl"):
            count_session(session, date, totals)
    return totals if totals["providers"] or totals["failed"] else None


def search_line(found: SearchCounts) -> str:
    providers = ", ".join(f"{name} {n}" for name, n in found["providers"].most_common())
    total = found["providers"].total() + found["failed"]
    parts = [f"{total}", providers, f"after a fallback {found['fallbacks']}", f"failed {found['failed']}"]
    return f"- Web searches: {'; '.join(part for part in parts if part)}."
