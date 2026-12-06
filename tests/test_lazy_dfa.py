
from src.dfa.nfa import NFA
from src.dfa.lazy_dfa import LazyDFA
from src.dfa.character_set import CharacterSet


def create_test_nfa():
    nfa = NFA({0, 1, 2}, 0, {2})
    nfa.add_transition(0, "a", 1)
    nfa.add_transition(1, "b", 2)
    return nfa


def test_lazy_dfa_accepts_valid_string():
    lazy = LazyDFA(create_test_nfa())

    assert lazy.accepts("ab")


def test_lazy_dfa_rejects_invalid_string():
    lazy = LazyDFA(create_test_nfa())

    assert not lazy.accepts("a")
    assert not lazy.accepts("ba")


def test_lazy_dfa_caches_transitions():
    lazy = LazyDFA(create_test_nfa())

    lazy.accepts("ab")
    first_count = lazy.transition_count

    lazy.accepts("ab")
    second_count = lazy.transition_count

    assert first_count == 2
    assert second_count == first_count


def test_lazy_dfa_handles_epsilon():
    nfa = NFA({0, 1}, 0, {1})
    nfa.add_transition(0, None, 1)

    lazy = LazyDFA(nfa)

    assert lazy.accepts("")


def test_lazy_dfa_supports_character_sets():
    nfa = NFA({0, 1}, 0, {1})
    nfa.add_transition(0, CharacterSet("abc"), 1)

    lazy = LazyDFA(nfa)

    assert lazy.accepts("a")
    assert lazy.accepts("b")
    assert not lazy.accepts("z")
