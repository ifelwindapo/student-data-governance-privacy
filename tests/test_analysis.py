
from src.analyze_policies import count_phrase


def test_count_phrase():
    text = "Privacy matters. Privacy protects students."

    assert count_phrase(text, "privacy") == 2


def test_partial_word():
    text = "The policy discusses privacy."

    assert count_phrase(text, "priv") == 0


def test_case_insensitive():
    text = "FERPA and ferpa"

    assert count_phrase(text, "ferpa") == 2
