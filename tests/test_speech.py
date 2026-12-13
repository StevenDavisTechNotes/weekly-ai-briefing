from weekly_ai_briefing.audio.speech_text import likely_abbreviations, markdown_to_speech_text, split_sentences


def test_headings_become_sentences():
    assert markdown_to_speech_text("## Quantum Computing:\n\nBody.") == "Quantum Computing.\nBody."


def test_footnote_references_are_removed():
    assert markdown_to_speech_text("Faster caches[^1]. More[^lab] here.") == "Faster caches. More here."


def test_links_keep_label_and_bare_urls_go():
    text = "See [the docs](https://example.com/x) or https://example.com/y now."
    assert markdown_to_speech_text(text) == "See the docs or now."


def test_footnote_definition_url_is_dropped():
    assert "example.com" not in markdown_to_speech_text("[^1]: [Title](https://example.com/a)")


def test_emphasis_bullets_quotes_and_rules_are_stripped():
    text = "- **Bold** and *italic*\n\n---\n\n> quoted\n\n1. numbered"
    assert markdown_to_speech_text(text) == "Bold and italic\nquoted\nnumbered"


def test_tables_and_code_blocks_are_skipped():
    text = "Before.\n\n| a | b |\n|---|---|\n| 1 | 2 |\n\n```\ncode\n```\n\nAfter."
    assert markdown_to_speech_text(text) == "Before.\n\nAfter."


def test_images_are_removed():
    assert markdown_to_speech_text("Hi ![alt](pic.png) there") == "Hi there"


def test_split_sentences_marks_the_end_of_each_paragraph():
    text = "The first sentence is long enough. The second one follows it.\n\nA new paragraph begins right here."
    assert split_sentences(text) == [
        ("The first sentence is long enough.", False),
        ("The second one follows it.", True),
        ("A new paragraph begins right here.", True),
    ]


def test_split_sentences_joins_short_pieces_to_a_neighbour():
    assert split_sentences("Dr. Smith spoke at length about it today.") == [
        ("Dr. Smith spoke at length about it today.", True),
    ]
    assert split_sentences("The committee met again on Tuesday. Ok.") == [
        ("The committee met again on Tuesday. Ok.", True),
    ]


def test_split_sentences_empty_text():
    assert split_sentences("  \n\n ") == []


def test_speech_text_drops_abbreviation_periods_so_they_are_not_sentence_ends():
    markdown = (
        "The U.S. Treasury sold notes, per 24/7 Wall St. on Friday, e.g. at 3 p.m. today, HP Inc. said, etc. "
        "Announcement No. 63 followed. No. That is wrong."
    )
    assert markdown_to_speech_text(markdown) == (
        "The US Treasury sold notes, per 24/7 Wall St on Friday, for example at 3 pm today, HP Inc said, etc "
        "Announcement No 63 followed. No. That is wrong."
    )


def test_likely_abbreviations_lists_only_unhandled_words_with_periods():
    markdown = "The U.S. and NASDAQ moved. The Gov. said the FOMC met. Sen. Lee spoke at 3 p.m., e.g. on Ph.D. pay."
    found = likely_abbreviations(markdown)
    assert list(found) == ["Gov.", "Ph.D."]
    assert (
        found["Gov."]
        == "...The US and NASDAQ moved. The Gov. said the FOMC met. Sen. Lee spoke at 3 pm, for example on P..."
    )
