import pytest

from weekly_ai_briefing.audio import voicing

BRIEFING = "## Orientation\n\nIntro.\n\n## Source Notes and Attribution\n\nSources.\n"


def test_select_sections_defaults_to_all():
    assert voicing.select_sections(None, 3) == {1, 2, 3}


def test_select_sections_rejects_out_of_range():
    with pytest.raises(ValueError, match="out of range"):
        voicing.select_sections([1, 4], 3)


@pytest.fixture
def generated(tmp_path, monkeypatch):
    history = tmp_path / "history"
    history.mkdir()
    (history / "2026-10-17-claude.md").write_text(BRIEFING, encoding="utf-8")
    monkeypatch.setattr(voicing, "MARKDOWN_FOLDER", history)
    monkeypatch.setattr(voicing, "MP3_FOLDER", tmp_path / "staged")
    made = []
    monkeypatch.setattr(
        voicing,
        "generate_mp3",
        lambda md, path, pronounced, checker: made.append((f"{path.parent.name}/{path.name}", md)) or [],
    )
    return made


def test_voice_writes_mp3s_for_voiced_sections_only(generated):
    voicing.voice_latest(None, check=False)
    assert [name for name, _ in generated] == ["ai-outlook-briefing-2026-10-17/2026-10-17-ai-outlook-briefing-01.mp3"]


def test_voice_section_filter(generated):
    voicing.voice_latest([2], check=False)
    assert generated == []


def test_voice_text_excludes_bottom_matter(generated):
    bottom_matter = (
        "---\n"
        'title: "T"\n'
        "publication_date: 2026-10-17\n"
        "survey_begin_date: 2026-10-11\n"
        "survey_last_date: 2026-10-17\n"
        'summary: "S"\n'
        "---\n"
    )
    (voicing.MARKDOWN_FOLDER / "2026-10-17-claude.md").write_text(
        BRIEFING + "\n" + bottom_matter,
        encoding="utf-8",
    )
    voicing.voice_latest(None, check=False)
    assert [md for _, md in generated] == ["## Orientation\n\nIntro.\n\n"]


def test_gemini_voicing_writes_to_its_own_folder_and_reads_escaped_markdown(tmp_path, monkeypatch):
    gemini = tmp_path / "gemini"
    gemini.mkdir()
    (gemini / "2026-10-10-gemini.md").write_text("## **Old**\n\nOld.\n", encoding="utf-8")
    (gemini / "2026-10-17-gemini.md").write_text(
        "# **Title**\n\n## **Orientation**\n\nA claim\\[^1\\].\n\n## **Source Notes and Attribution**\n\nSources.\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(voicing, "GEMINI_FOLDER", gemini)
    monkeypatch.setattr(voicing, "MP3_FOLDER", tmp_path / "staged")
    monkeypatch.setattr(voicing, "read_lexicon", lambda: {})
    made = []
    monkeypatch.setattr(
        voicing,
        "generate_mp3",
        lambda md, path, pronounced, checker: made.append((f"{path.parent.name}/{path.name}", md)) or [],
    )
    voicing.voice_gemini(None, check=False)
    assert made == [("2026-10-17-gemini/2026-10-17-gemini-01.mp3", "# Title\n\n## Orientation\n\nA claim[^1].\n\n")]
