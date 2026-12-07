
from src.dfa.nfa import NFA
from src.dfa.subset_construction import subset_construction_steps
from src.dfa.subset_construction import subset_construction

def test_subset_construction_steps():
    nfa = NFA(
        states={0, 1, 2},
        start_state=0,
        accept_states={2},
        transitions={
            (0, None): {1},
            (1, "a"): {2},
        },
    )

    steps = subset_construction_steps(nfa)

    assert steps[0]["type"] == "start"
    assert steps[0]["state_id"] == 0

    created_states = [
        step for step in steps
        if step["type"] == "state_created"
    ]

    assert len(created_states) == 1
    assert created_states[0]["is_accepting"] is True

    transitions = [
        step for step in steps
        if step["type"] == "transition_created"
    ]

    assert len(transitions) == 1
    assert transitions[0]["symbol_group"] == ["a"]
    assert transitions[0]["source"] == 0
    assert transitions[0]["target"] == 1


def test_empty_nfa_language_steps():
    nfa = NFA(
        states={0},
        start_state=0,
        accept_states=set(),
        transitions={},
    )

    steps = subset_construction_steps(nfa)

    assert len(steps) == 1
    assert steps[0]["type"] == "start"
def test_start_event_marks_accepting_state():
    nfa = NFA(
        states={0},
        start_state=0,
        accept_states={0},
        transitions={},
    )

    steps = subset_construction_steps(nfa)

    assert steps[0]["type"] == "start"
    assert steps[0]["is_accepting"] is True

def test_steps_match_eager_subset_construction():
    nfa = NFA(
        states={0, 1, 2, 3, 4},
        start_state=0,
        accept_states={4},
        transitions={
            (0, None): {1, 2},
            (1, "a"): {3},
            (2, "a"): {3},
            (3, "b"): {4},
            (2, "c"): {4},
        },
    )

    dfa = subset_construction(nfa)
    steps = subset_construction_steps(nfa)

    # Reconstruct states from step events
    step_states = {
        step["state_id"]: frozenset(step["nfa_states"])
        for step in steps
        if step["type"] in ("start", "state_created")
    }

    assert set(step_states) == dfa.states

    # Reconstruct accepting states
    step_accepting = {
        step["state_id"]
        for step in steps
        if step.get("is_accepting", False)
    }

    assert step_accepting == dfa.accept_states

    # Reconstruct transitions
    step_transitions = {}

    for step in steps:
        if step["type"] == "transition_created":
            for symbol in step["symbol_group"]:
                step_transitions[
                    (step["source"], symbol)
                ] = step["target"]

    assert step_transitions == dfa.transitions
