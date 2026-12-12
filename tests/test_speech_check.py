import numpy as np
import pytest

from weekly_ai_briefing.audio import speech_check as sc


def test_best_takes_retakes_only_flagged_sentences_until_one_is_clean():
    voiced: list[str] = []

    def say(text: str) -> np.ndarray:
        voiced.append(text)
        return np.array([len(voiced) - 1], dtype=np.float32)  # take numbers 0, 1, 2, ...

    bad = {0, 2, 3}  # the first take of "a" and its next two retakes

    def check(texts: list[str], takes: list[np.ndarray]) -> list[list[sc.Flag]]:
        return [[sc.Flag("w", "x", 0.5)] if int(take[0]) in bad else [] for take in takes]

    takes, flags = sc.best_takes(["a", "b"], say, check)
    assert voiced == ["a", "b", "a", "a", "a"]  # "b" was clean and never retaken
    assert [int(take[0]) for take in takes] == [4, 1]
    assert flags == [[], []]


def test_best_takes_keeps_the_first_take_on_a_tie_and_the_one_with_fewest_flags():
    counts = {0: 2, 1: 2, 2: 1, 3: 3}
    calls = []

    def say(text: str) -> np.ndarray:
        calls.append(text)
        return np.array([len(calls) - 1], dtype=np.float32)

    def check(texts: list[str], takes: list[np.ndarray]) -> list[list[sc.Flag]]:
        return [[sc.Flag("w", "x", 0.5)] * counts[int(take[0])] for take in takes]

    takes, flags = sc.best_takes(["a"], say, check)
    assert int(takes[0][0]) == 2 and len(flags[0]) == 1  # take 1 tied take 0; take 2 had fewer; take 3 was worse


class FakeChecker(sc.SpeechChecker):
    def __init__(self, words: list[tuple[str, float]]) -> None:
        super().__init__(lambda text: text)  # letters stand in for phonemes
        self.words = words

    def transcribe(self, samples: np.ndarray) -> list[tuple[str, float]]:
        return self.words


def test_check_flags_words_that_sound_different_by_sentence_and_ignores_short_words(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr(sc, "to_whisper_samples", lambda samples, rate: samples)
    heard = [
        ("Quantum", 0.0),
        ("ran", 1.0),
        ("fast", 2.0),
        ("Tell", 3.0),
        ("u", 4.0),
        ("s", 4.5),
        ("now", 5.0),
        ("Preprint", 6.0),
        ("is", 7.0),
        ("common", 8.0),
    ]
    checker = FakeChecker(heard)
    texts = ["Quantinuum ran fast.", "Tell us now.", "Preprint is common."]
    takes = [np.zeros(100, dtype=np.float32)] * 3
    flags = checker.check(texts, takes, 24000, {})
    assert [[flag.expected for flag in found] for found in flags] == [["quantinuum"], [], []]
    assert flags[0][0].heard == "quantum" and flags[0][0].sound < sc.SOUND_MATCH


def test_sound_match_uses_the_given_ipa_for_a_pronounced_name():
    phonemize = lambda text: text.replace("c", "k")  # noqa: E731
    assert sc.sound_match("cat", "kat", {}, phonemize) == 1.0
    assert sc.sound_match("cat", "kat", {"cat": "dɔɡ"}, phonemize) < 0.5
    assert sc.sound_match("cat", "(nothing)", {}, phonemize) == 0.0
