
from src.dfa.subset_construction import subset_construction
from src.dfa.nfa import NFA


def test_simple_nfa_conversion():
    nfa = NFA({0, 1, 2}, 0, {2})
    nfa.add_transition(0, "a", 1)
    nfa.add_transition(1, "b", 2)

    dfa = subset_construction(nfa)

    assert dfa.accepts("ab")
    assert not dfa.accepts("a")
    assert not dfa.accepts("b")


def test_epsilon_transition_conversion():
    nfa = NFA({0, 1, 2}, 0, {2})
    nfa.add_transition(0, None, 1)
    nfa.add_transition(1, "a", 2)

    dfa = subset_construction(nfa)

    assert dfa.accepts("a")
    assert not dfa.accepts("")


def test_nfa_with_multiple_accepting_paths():
    nfa = NFA({0, 1, 2, 3}, 0, {2, 3})
    nfa.add_transition(0, "a", 1)
    nfa.add_transition(1, "b", 2)
    nfa.add_transition(1, "c", 3)

    dfa = subset_construction(nfa)

    assert dfa.accepts("ab")
    assert dfa.accepts("ac")
    assert not dfa.accepts("a")


def test_empty_string_acceptance():
    nfa = NFA({0, 1}, 0, {1})
    nfa.add_transition(0, None, 1)

    dfa = subset_construction(nfa)

    assert dfa.accepts("")
