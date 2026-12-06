
from itertools import product

from src.dfa.dfa import DFA
from src.dfa.minimization import hopcroft_minimize


def test_minimization_preserves_language():
    dfa = DFA({0, 1, 2}, 0, {2})

    dfa.add_transition(0, "a", 1)
    dfa.add_transition(1, "b", 2)

    minimized = hopcroft_minimize(dfa)

    for word in ["", "a", "b", "ab", "ba", "abb"]:
        assert dfa.accepts(word) == minimized.accepts(word)


def test_equivalent_states_are_merged():
    dfa = DFA({0, 1, 2, 3}, 0, {3})

    dfa.add_transition(0, "a", 1)
    dfa.add_transition(0, "b", 2)
    dfa.add_transition(1, "a", 3)
    dfa.add_transition(2, "a", 3)

    minimized = hopcroft_minimize(dfa)

    assert len(minimized.states) == 3


def test_unreachable_states_are_removed():
    dfa = DFA({0, 1, 2}, 0, {1})

    dfa.add_transition(0, "a", 1)
    dfa.add_transition(2, "a", 2)

    minimized = hopcroft_minimize(dfa)

    assert len(minimized.states) == 2
    assert minimized.accepts("a")


def test_empty_language():
    dfa = DFA({0, 1}, 0, set())

    minimized = hopcroft_minimize(dfa)

    assert not minimized.accepts("")
    assert not minimized.accepts("a")


def test_minimization_preserves_language_exhaustively():
    dfa = DFA({0, 1, 2, 3, 4}, 0, {2, 4})

    dfa.add_transition(0, "a", 1)
    dfa.add_transition(0, "b", 3)
    dfa.add_transition(1, "a", 2)
    dfa.add_transition(2, "a", 2)
    dfa.add_transition(2, "b", 3)
    dfa.add_transition(3, "a", 3)
    dfa.add_transition(3, "b", 3)
    dfa.add_transition(4, "a", 4)
    dfa.add_transition(4, "b", 4)

    minimized = hopcroft_minimize(dfa)

    for length in range(6):
        for symbols in product("ab", repeat=length):
            test_string = "".join(symbols)

            assert dfa.accepts(test_string) == minimized.accepts(test_string)


def test_empty_alphabet_minimization():
    dfa = DFA({0, 1}, 0, set())

    minimized = hopcroft_minimize(dfa)

    assert minimized.start_state in minimized.states
    assert minimized.accept_states == set()
    assert minimized.accepts("") is False
    assert minimized.accepts("a") is False
