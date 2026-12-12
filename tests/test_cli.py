import pytest
from test_checks import edition

from weekly_ai_briefing import __main__ as cli
from weekly_ai_briefing.audio import voicing
from weekly_ai_briefing.edition import checks


def test_a_command_is_required():
    with pytest.raises(SystemExit) as exit_info:
        cli.main([])
    assert exit_info.value.code == 2


def test_options_belong_to_their_command():
    with pytest.raises(SystemExit):
        cli.build_parser().parse_args(["email", "--section", "1"])


def test_generate_defaults_to_all_phases_in_order():
    assert cli.build_parser().parse_args(["generate"]).phases == ["A", "B", "C", "D"]


def test_generate_checks_the_date():
    assert cli.build_parser().parse_args(["generate", "D", "B", "--date", "2026-11-21"]).phases == ["D", "B"]
    with pytest.raises(SystemExit):
        cli.build_parser().parse_args(["generate", "--date", "21 November"])


def test_phase_letters_match_the_phases():
    from weekly_ai_briefing.generation.phases import PHASES

    assert cli.PHASE_LETTERS == list(PHASES)


def test_check_reports_and_sets_the_exit_code(tmp_path, capsys):
    good, bad = tmp_path / "good.md", tmp_path / "bad.md"
    good.write_text(edition(), encoding="utf-8")
    bad.write_text(edition(metadata=""), encoding="utf-8")
    assert cli.main(["check", str(good)]) == 0
    assert "passed" in capsys.readouterr().out
    assert cli.main(["check", str(good), str(bad)]) == 1
    assert "the edition does not end with a --- delimited metadata block" in capsys.readouterr().out


def test_check_latest_checks_the_newest_edition(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(cli, "MARKDOWN_FOLDER", tmp_path)
    (tmp_path / "2026-11-21-ai-outlook-briefing.md").write_text(edition(metadata=""), encoding="utf-8")
    (tmp_path / "2026-11-28-ai-outlook-briefing.md").write_text(edition(), encoding="utf-8")
    (tmp_path / "statement_of_intent.md").write_text("# Intent\n", encoding="utf-8")
    assert cli.main(["check", "--latest"]) == 0
    assert "2026-11-28-ai-outlook-briefing.md: passed" in capsys.readouterr().out


def test_check_without_files_is_an_error(capsys):
    assert cli.main(["check"]) == 1
    assert "name edition files" in capsys.readouterr().err


def test_a_section_out_of_range_is_an_error_not_a_traceback(tmp_path, monkeypatch, capsys):
    (tmp_path / "2026-10-17-ai-outlook-briefing.md").write_text("## A\n\nText.\n\n## B\n\nMore.\n", encoding="utf-8")
    monkeypatch.setattr(voicing, "MARKDOWN_FOLDER", tmp_path)
    assert cli.main(["voice", "--section", "9"]) == 1
    assert "out of range" in capsys.readouterr().err


def test_interrupt_is_reported_and_exits_130(monkeypatch, capsys):
    def interrupted(args):
        raise KeyboardInterrupt

    monkeypatch.setattr(checks, "check_path", interrupted)
    assert cli.main(["check", "x.md"]) == 130
    assert "Interrupted" in capsys.readouterr().out
