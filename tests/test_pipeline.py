import pytest

from weekly_ai_briefing.publishing import pipeline


@pytest.fixture
def calls(tmp_path, monkeypatch):
    (tmp_path / "2026-10-17-claude.md").write_text("x", encoding="utf-8")
    made: list[str] = []
    monkeypatch.setattr(pipeline, "MARKDOWN_FOLDER", tmp_path)
    monkeypatch.setattr(pipeline, "run", lambda description, *command: made.append(description))
    monkeypatch.setattr(pipeline, "check_path", lambda path: made.append("check") or ([], 0))
    monkeypatch.setattr(pipeline, "runs_folder", lambda: tmp_path)
    monkeypatch.setattr(pipeline, "check_review", lambda date: made.append("review") or (1, 0, []))
    monkeypatch.setattr(pipeline, "voice_latest", lambda requested, check: made.append("voice"))
    monkeypatch.setattr(pipeline, "convert_edition", lambda source: made.append("blogger") or [])
    monkeypatch.setattr(pipeline, "publish_site", lambda date, upload: made.append("site") or [])
    monkeypatch.setattr(pipeline, "page_is_live", lambda url: True)
    monkeypatch.setattr(pipeline, "send_latest_edition", lambda: made.append("email"))
    monkeypatch.setattr(pipeline, "update_index", lambda date: made.append("index"))
    monkeypatch.setattr(pipeline, "audit_audio", lambda date, sections: made.append("audit"))
    monkeypatch.setattr(pipeline, "prune_and_report", lambda: made.append("prune"))
    monkeypatch.setattr(pipeline.time, "sleep", lambda seconds: None)
    return made


def test_release_runs_every_step_in_order(calls):
    pipeline.run_release()
    assert calls == [
        "The test suite",
        "check",
        "voice",
        "blogger",
        "site",
        "git add",
        "git commit",
        "git push",
        "email",
        "index",
        "audit",
        "prune",
    ]


def test_a_failing_edition_check_stops_before_voicing(calls, monkeypatch):
    monkeypatch.setattr(pipeline, "check_path", lambda path: (["too long"], 0))
    with pytest.raises(RuntimeError, match="too long"):
        pipeline.run_release()
    assert calls == ["The test suite"]


def write_edition_check(folder):
    (folder / "2026-10-17").mkdir()
    (folder / "2026-10-17" / "edition_check.md").write_text("x", encoding="utf-8")


def test_an_edition_with_an_edition_check_is_reviewed_before_voicing(calls, tmp_path):
    write_edition_check(tmp_path)
    pipeline.run_release()
    assert calls[:4] == ["The test suite", "check", "review", "voice"]


def test_an_open_edition_check_stops_before_voicing(calls, tmp_path, monkeypatch):
    write_edition_check(tmp_path)
    monkeypatch.setattr(pipeline, "check_review", lambda date: (1, 1, ["difference 1: not settled"]))
    with pytest.raises(RuntimeError, match="not settled"):
        pipeline.run_release()
    assert calls == ["The test suite", "check"]


def test_a_page_that_never_goes_live_stops_before_the_email(calls, monkeypatch):
    clock = iter(range(0, 10_000, 100))
    monkeypatch.setattr(pipeline.time, "monotonic", lambda: next(clock))
    monkeypatch.setattr(pipeline, "page_is_live", lambda url: False)
    with pytest.raises(RuntimeError, match="Timed out"):
        pipeline.run_release()
    assert "email" not in calls
    assert calls[-1] == "git push"
