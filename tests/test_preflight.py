import json
from pathlib import Path
from typing import Any

import pytest

from weekly_ai_briefing import __main__ as cli
from weekly_ai_briefing.config import OMP_AGENTS, OMP_HELPERS, PHASE_MODELS
from weekly_ai_briefing.generation import preflight as p

GOOD_SETTINGS: dict[str, Any] = {
    "task.capEffortAtParent": False,
    "task.agentModelOverrides": {"reviewer": "openai/other"},
    "task.agentPrewalk": {"briefing-a-research": "off"},
    "task.agentPrewalkAuto": {},
    "task.disabledAgents": ["sonic"],
}


def good_runs() -> list[p.AgentRun]:
    return [
        p.AgentRun(agent=agent, model=f"{p.PROVIDER}/{model}", effort=effort, error=None)
        for _, agent, model, effort in p.agent_table()
    ]


def test_repository_files_agree_on_models_and_agents() -> None:
    assert list(OMP_AGENTS) == list(PHASE_MODELS)
    assert p.file_problems() == []
    assert {agent for _, agent, _, _ in OMP_HELPERS} <= set(p.agent_names())


def test_a_helper_on_another_model_than_config_says_is_reported() -> None:
    runs = good_runs()
    helper = runs[-1]
    runs[-1] = p.AgentRun(agent=helper.agent, model="anthropic/claude-other", effort=helper.effort, error=None)
    (problem,) = p.run_problems(runs)
    assert helper.agent in problem and "claude-other" in problem


def test_a_model_changed_in_config_only_is_reported_for_both_files(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setitem(PHASE_MODELS, "A", ("claude-other", "high"))
    problems = p.file_problems()
    assert len(problems) == 2
    assert "manual_trigger.md" in problems[0] and "briefing-a-research.md" in problems[1]


def test_settings_for_other_agents_are_accepted() -> None:
    assert p.setting_problems(GOOD_SETTINGS.__getitem__) == []


@pytest.mark.parametrize(
    ("key", "value"),
    [
        ("task.capEffortAtParent", True),
        ("task.agentModelOverrides", {"briefing-c-model-update": "openai/other"}),
        ("task.agentPrewalk", {"briefing-c-model-update": "@smol"}),
        ("task.disabledAgents", ["briefing-c-model-update"]),
    ],
)
def test_a_harmful_setting_is_named(key: str, value: Any) -> None:
    (problem,) = p.setting_problems((GOOD_SETTINGS | {key: value}).__getitem__)
    assert key in problem


def test_agent_runs_are_judged_by_what_they_used() -> None:
    runs = good_runs()
    assert p.run_problems(runs) == []
    capped = p.AgentRun(agent=runs[0].agent, model=runs[0].model, effort="low", error=None)
    refused = p.AgentRun(agent=runs[1].agent, model=runs[1].model, effort="high", error="400 not supported")
    problems = p.run_problems([capped, refused, runs[2]])
    assert ["at low" in problems[0], "400 not supported" in problems[1], "did not start" in problems[2]] == [True] * 3


def test_session_file_gives_the_effort_sent_not_the_one_configured(tmp_path: Path) -> None:
    entries: list[dict[str, Any]] = [
        {"type": "thinking_level_change", "thinkingLevel": "high"},
        {"type": "session_init", "agent": "briefing-d-writing"},
        {"type": "message", "message": {"role": "user", "content": []}},
        {
            "type": "message",
            "message": {
                "role": "assistant",
                "provider": "anthropic",
                "model": "claude-x",
                "requestControls": {"effort": {"topLevel": "low"}},
            },
        },
    ]
    session = tmp_path / "s.jsonl"
    session.write_text("\n".join(json.dumps(entry) for entry in entries), encoding="utf-8")
    assert p.read_agent_run(session) == p.AgentRun("briefing-d-writing", "anthropic/claude-x", "low", None)


@pytest.mark.parametrize(
    ("output", "warned_of"),
    [
        ("\x1b[38;2;1;2;3mProvider:\x1b[39m Parallel  |", None),
        ("Provider: Anthropic |", "Anthropic"),
        ("no metadata", "unknown provider"),
    ],
)
def test_a_search_answered_by_another_provider_is_warned_of(output: str, warned_of: str | None) -> None:
    warnings = p.search_warnings(lambda arguments: output)
    assert warnings == [] if warned_of is None else warned_of in warnings[0]


def test_a_failed_search_is_a_warning_not_a_crash() -> None:
    def fail(arguments: object) -> str:
        raise RuntimeError("omp q failed: All web search providers failed")

    (warning,) = p.search_warnings(fail)
    assert "All web search providers failed" in warning


def test_agents_are_not_started_when_a_setting_is_wrong(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    def not_expected() -> None:
        raise AssertionError("the agents were started")

    monkeypatch.setattr(p, "setting_problems", lambda: ["task.capEffortAtParent is true"])
    monkeypatch.setattr(p, "probe_agents", not_expected)
    assert cli.main(["preflight"]) == 1
    assert "task.capEffortAtParent is true" in capsys.readouterr().out
