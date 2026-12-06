
from src.dfa.dfa import DFA
from src.dfa.brzozowski import brzozowski_minimize
from src.dfa.minimization import hopcroft_minimize

def test_brzozowski_preserves_language():
    dfa = DFA({0, 1, 2}, 0, {2})

    dfa.add_transition(0, "a", 1)
    dfa.add_transition(1, "b", 2)

    minimized = brzozowski_minimize(dfa)

    for word in ["", "a", "b", "ab", "ba", "abb"]:
        assert dfa.accepts(word) == minimized.accepts(word)


def test_brzozowski_merges_equivalent_states():
    dfa = DFA({0, 1, 2, 3}, 0, {3})

    dfa.add_transition(0, "a", 1)
    dfa.add_transition(0, "b", 2)
    dfa.add_transition(1, "a", 3)
    dfa.add_transition(2, "a", 3)

    minimized = brzozowski_minimize(dfa)

    assert len(minimized.states) == 3


def test_brzozowski_empty_language():
    dfa = DFA({0, 1}, 0, set())

    minimized = brzozowski_minimize(dfa)

    assert not minimized.accepts("")
    assert not minimized.accepts("a")
def test_both_minimization_algorithms_agree():
    dfa = DFA({0, 1, 2, 3}, 0, {3})

    dfa.add_transition(0, "a", 1)
    dfa.add_transition(0, "b", 2)
    dfa.add_transition(1, "a", 3)
    dfa.add_transition(2, "a", 3)

    hopcroft_result = hopcroft_minimize(dfa)
    brzozowski_result = brzozowski_minimize(dfa)

    for length in range(5):
        from itertools import product

        for symbols in product("ab", repeat=length):
            word = "".join(symbols)

            assert hopcroft_result.accepts(word) == brzozowski_result.accepts(word)