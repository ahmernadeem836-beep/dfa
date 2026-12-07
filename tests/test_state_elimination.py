
from src.dfa.dfa import DFA
from src.dfa.state_elimination import state_elimination


def test_single_transition():
    dfa = DFA(
        states={0, 1},
        start_state=0,
        accept_states={1},
        transitions={(0, "a"): 1},
    )
    assert str(state_elimination(dfa)) == "a"


def test_loop():
    dfa = DFA(
        states={0},
        start_state=0,
        accept_states={0},
        transitions={(0, "a"): 0},
    )
    assert str(state_elimination(dfa)) == "(a)*"


def test_union_paths():
    dfa = DFA(
        states={0, 1},
        start_state=0,
        accept_states={1},
        transitions={(0, "a"): 1, (0, "b"): 1},
    )
    result = state_elimination(dfa)
    assert "a" in str(result)
    assert "b" in str(result)


def test_empty_language():
    dfa = DFA(
        states={0, 1},
        start_state=0,
        accept_states=set(),
        transitions={},
    )
    assert str(state_elimination(dfa)) == "∅"


def test_epsilon_language():
    dfa = DFA(
        states={0},
        start_state=0,
        accept_states={0},
        transitions={},
    )
    assert str(state_elimination(dfa)) == "ε"
