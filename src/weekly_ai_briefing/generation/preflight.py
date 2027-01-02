"""Checks, before a run in the omp agent harness, that each phase will get its own model and effort.

omp takes them from the agents in .omp/agents/, but the user's own omp settings can silently override those agents, and
they are changed for other projects too. The check reads the repository's files and omp's effective settings, then
starts every phase agent with a one-word task and reads from omp's session files which model and effort it really used.
Last, it runs one web search and warns if the expected provider did not answer it.
"""

import json
import re
import shutil
import subprocess
import tempfile
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from weekly_ai_briefing.config import (
    OMP_AGENT_FOLDER,
    OMP_AGENTS,
    OMP_HELPERS,
    OMP_SEARCH_PROVIDER,
    PHASE_MODELS,
    TRIGGER_PROMPT,
)

PROVIDER = "anthropic"
OMP_TIMEOUT_SECONDS = 180
# The session that starts the agents thinks less than they should, so an effort cap shows up in the probe.
PROBE_MODEL = f"{PROVIDER}/claude-haiku-5-5"
PROBE_PARENT_EFFORT = "low"
PROBE_PROMPT = (
    "Test only. In one task call start one subagent with each of these agents: {agents}. Each one's whole task: "
    "'Configuration test, not a briefing run. Read no files, call no tools, write nothing. Reply with the word READY.' "
    "Wait for all of them, then report each result or its exact error."
)
SEARCH_PROBE_QUERY = "NIST post-quantum cryptography"
ANSI_ESCAPE = re.compile(r"\x1b\[[0-9;]*m")
SEARCH_ANSWERED_BY = re.compile(r"Provider:\s*(\S+)")
# Settings that map an agent's name to another model; the value "off" switches the last two off.
MODEL_SETTINGS = ("task.agentModelOverrides", "task.agentPrewalk", "task.agentPrewalkAuto")
AGENT_FIELD = re.compile(r"^(name|model|thinking-level): (\S+)$", re.MULTILINE)


@dataclass(frozen=True)
class AgentRun:
    """What one started agent used, from its session file. An error is the provider's message."""

    agent: str
    model: str | None
    effort: str | None
    error: str | None


def agent_table() -> list[tuple[str, str, str, str]]:
    """Every agent a run starts, as (label, agent, model, effort): the phases', then their helpers."""
    return [(phase, agent, *PHASE_MODELS[phase]) for phase, agent in OMP_AGENTS.items()] + list(OMP_HELPERS)


def agent_names() -> list[str]:
    return [agent for _, agent, _, _ in agent_table()]


def file_problems() -> list[str]:
    """Differences between config.py, the table in the manual trigger prompt and the agent files."""
    trigger = TRIGGER_PROMPT.read_text(encoding="utf-8")
    problems: list[str] = []
    for label, agent, model, effort in agent_table():
        row = re.search(rf"^\| {label}, [^|]+\| `(claude-[^`]+)` \| (\w+) \| `([^`]+)` \|$", trigger, re.MULTILINE)
        if row is None or row.groups() != (model, effort, agent):
            found = " ".join(row.groups()) if row else "no row"
            problems.append(f"{TRIGGER_PROMPT}: phase {label} is {found}; config.py has {model} {effort} {agent}")
        path = OMP_AGENT_FOLDER / f"{agent}.md"
        if not path.is_file():
            problems.append(f"{path} is missing")
            continue
        fields = dict(AGENT_FIELD.findall(path.read_text(encoding="utf-8")))
        expected = {"name": agent, "model": f"{PROVIDER}/{model}", "thinking-level": effort}
        problems += [
            f"{path}: {name} is {fields.get(name)}; it should be {value}"
            for name, value in expected.items()
            if fields.get(name) != value
        ]
    return problems


def run_omp(arguments: Sequence[str]) -> str:
    """Runs omp in the current folder and returns its standard output."""
    executable = shutil.which("omp")
    if executable is None:
        raise RuntimeError("omp is not on the PATH; the preflight is only for runs in the omp harness")
    try:
        result = subprocess.run(
            [executable, *arguments],
            capture_output=True,
            text=True,
            encoding="utf-8",
            stdin=subprocess.DEVNULL,
            timeout=OMP_TIMEOUT_SECONDS,
        )
    except subprocess.TimeoutExpired as error:
        raise RuntimeError(f"omp {arguments[0]} did not finish in {OMP_TIMEOUT_SECONDS} seconds") from error
    if result.returncode != 0:
        raise RuntimeError(f"omp {arguments[0]} failed: {(result.stderr or result.stdout).strip()[-500:]}")
    return result.stdout


def omp_setting(key: str) -> Any:
    """The effective value of one omp setting, with this repository's .omp/config.yml applied."""
    return json.loads(run_omp(["config", "get", key, "--json"]))["value"]


def setting_problems(setting: Callable[[str], Any] = omp_setting) -> list[str]:
    """omp settings that would change a phase agent's model or effort, or stop it from starting."""
    problems: list[str] = []
    if setting("task.capEffortAtParent"):
        problems.append("task.capEffortAtParent is true; set it to false in .omp/config.yml")
    for key in MODEL_SETTINGS:
        entries = setting(key)
        problems += [
            f"{key} sets {agent} to {entries[agent]}; remove that entry from ~/.omp/agent/config.yml"
            for agent in agent_names()
            if entries.get(agent, "off") != "off"
        ]
    disabled = setting("task.disabledAgents")
    problems += [
        f"task.disabledAgents lists {agent}; remove it from ~/.omp/agent/config.yml"
        for agent in agent_names()
        if agent in disabled
    ]
    return problems


def read_agent_run(session: Path) -> AgentRun | None:
    """The agent run a session file records, or None for a session that is not a subagent's.

    The effort is the one sent with the request. The file's thinking_level_change entry is not used: it holds the
    configured effort, and still says "high" when omp has capped the request to less.
    """
    agent = model = effort = error = None
    for line in session.read_text(encoding="utf-8").splitlines():
        entry = json.loads(line)
        match entry["type"]:
            case "session_init":
                agent = entry.get("agent")
            case "message" if entry["message"]["role"] == "assistant":
                message = entry["message"]
                model = f"{message['provider']}/{message['model']}"
                effort = message.get("requestControls", {}).get("effort", {}).get("topLevel")
                error = message.get("errorMessage")
    return AgentRun(agent=agent, model=model, effort=effort, error=error) if agent else None


def probe_agents() -> tuple[list[AgentRun], str]:
    """Starts every phase agent once; returns what each used, and the starting session's report."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        report = run_omp(
            [
                "-p",
                "--model",
                PROBE_MODEL,
                "--thinking",
                PROBE_PARENT_EFFORT,
                "--session-dir",
                folder,
                "--tools",
                "task,wait",
                PROBE_PROMPT.format(agents=", ".join(agent_names())),
            ],
        )
        runs = [read_agent_run(path) for path in sorted(Path(folder).rglob("*.jsonl"))]
    return [run for run in runs if run is not None], report.strip()


def run_problems(runs: Sequence[AgentRun]) -> list[str]:
    """Phase agents that did not run, or ran on another model or effort than their phase's."""
    problems: list[str] = []
    for _, agent, model, effort in agent_table():
        own = [run for run in runs if run.agent == agent]
        if not own:
            problems.append(f"{agent} did not start")
        expected = (f"{PROVIDER}/{model}", effort)
        for run in own:
            if run.error:
                problems.append(f"{agent} failed on {run.model}: {run.error}")
            elif (run.model, run.effort) != expected:
                problems.append(f"{agent} ran on {run.model} at {run.effort}; it should be {' at '.join(expected)}")
    return problems


def search_warnings(run: Callable[[Sequence[str]], str] = run_omp) -> list[str]:
    """Whether a web search is answered by the expected provider. A warning: the run can go on with a fallback.

    One search catches a bad key or a limit already in force, not a limit the run's own searches reach later.
    """
    try:
        output = run(["q", "--compact", "--limit", "1", SEARCH_PROBE_QUERY])
    except RuntimeError as error:
        return [f"the test web search failed: {error}"]
    answered = SEARCH_ANSWERED_BY.search(ANSI_ESCAPE.sub("", output))
    if answered and answered[1].lower() == OMP_SEARCH_PROVIDER:
        return []
    provider = answered[1] if answered else "an unknown provider"
    return [
        f"the test web search was answered by {provider}, not {OMP_SEARCH_PROVIDER}; check PARALLEL_API_KEY in .env"
        " and the web role in ~/.omp/agent/config.yml",
    ]


def preflight() -> list[str]:
    """Every problem found. The agents are started only when the files and settings are right."""
    problems = file_problems() + setting_problems()
    if problems:
        return problems
    runs, report = probe_agents()
    problems = run_problems(runs)
    if problems:
        problems.append(f"the session that started the agents reported: {report}")
    return problems
