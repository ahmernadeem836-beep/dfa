
import pytest

from src.dfa.alphabet import Alphabet
from src.dfa.character_set import CharacterSet
from src.dfa.nfa import NFA


def test_alphabet_removes_duplicates():
    alphabet = Alphabet(["a", "b", "a"])

    assert len(alphabet) == 2
    assert list(alphabet) == ["a", "b"]


def test_alphabet_membership():
    alphabet = Alphabet(["a", "b"])

    assert "a" in alphabet
    assert "z" not in alphabet


def test_alphabet_rejects_empty_symbols():
    with pytest.raises(ValueError):
        Alphabet(["a", ""])


def test_character_set_matches_characters():
    charset = CharacterSet(["a", "b", "c"])

    assert charset.matches("a")
    assert not charset.matches("z")


def test_negated_character_set():
    charset = CharacterSet(["a", "b"], negated=True)

    assert charset.matches("z")
    assert not charset.matches("a")


def test_epsilon_closure():
    nfa = NFA({0, 1, 2}, 0, {2})
    nfa.add_transition(0, None, 1)
    nfa.add_transition(1, None, 2)

    assert nfa.epsilon_closure({0}) == {0, 1, 2}


def test_epsilon_closure_handles_cycles():
    nfa = NFA({0, 1}, 0, {1})
    nfa.add_transition(0, None, 1)
    nfa.add_transition(1, None, 0)

    assert nfa.epsilon_closure({0}) == {0, 1}


def test_nfa_move():
    nfa = NFA({0, 1, 2}, 0, {2})
    nfa.add_transition(0, "a", 1)
    nfa.add_transition(1, "b", 2)

    assert nfa.move({0}, "a") == {1}
    assert nfa.move({1}, "b") == {2}


def test_nfa_character_set_transition():
    nfa = NFA({0, 1}, 0, {1})
    nfa.add_transition(0, CharacterSet(["a", "b"]), 1)

    assert nfa.move({0}, "a") == {1}
    assert nfa.move({0}, "b") == {1}
    assert nfa.move({0}, "z") == set()


def test_invalid_transition_state():
    nfa = NFA({0, 1}, 0, {1})

    with pytest.raises(ValueError):
        nfa.add_transition(0, "a", 5)
