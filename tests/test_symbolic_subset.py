
from src.dfa.nfa import NFA
from src.dfa.character_set import CharacterSet
from src.dfa.subset_construction import subset_construction


def test_character_set_subset_construction():
    nfa = NFA({0, 1}, 0, {1})
    nfa.add_transition(0, CharacterSet("abc"), 1)

    dfa = subset_construction(nfa)

    assert dfa.accepts("a")
    assert dfa.accepts("b")
    assert dfa.accepts("c")
    assert not dfa.accepts("z")


def test_negated_character_set_subset_construction():
    nfa = NFA({0, 1}, 0, {1})
    nfa.add_transition(
        0,
        CharacterSet("a", negated=True),
        1,
    )

    dfa = subset_construction(nfa, alphabet=["a", "b", "c"])

    assert not dfa.accepts("a")
    assert dfa.accepts("b")
    assert dfa.accepts("c")
