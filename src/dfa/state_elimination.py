from .dfa import DFA
from .regex_expression import (
    Regex,
    EMPTY,
    EPSILON,
    literal,
    union,
    concatenate,
    kleene_star,
)


def state_elimination(dfa: DFA) -> Regex:
    """
    Convert a DFA into an equivalent regular expression
    using the State Elimination algorithm.
    """

    for _, symbol in dfa.transitions:
        if not isinstance(symbol, str) or len(symbol) != 1:
            raise NotImplementedError(
                "State elimination currently supports literal transitions only."
            )

    new_start = max(dfa.states, default=-1) + 1
    new_final = new_start + 1

    states = set(dfa.states) | {new_start, new_final}

    transitions = {}

    def get_edge(source, destination):
        return transitions.get((source, destination), EMPTY)

    def add_edge(source, destination, expression):
        transitions[(source, destination)] = union(
            get_edge(source, destination),
            expression,
        )

    add_edge(new_start, dfa.start_state, EPSILON)

    for accept_state in dfa.accept_states:
        add_edge(accept_state, new_final, EPSILON)

    for (source, symbol), destination in dfa.transitions.items():
        add_edge(source, destination, literal(symbol))

    states_to_eliminate = sorted(dfa.states)

    for state in states_to_eliminate:
        loop = kleene_star(get_edge(state, state))

        incoming = [
            s for s in states
            if s != state and get_edge(s, state) != EMPTY
        ]

        outgoing = [
            s for s in states
            if s != state and get_edge(state, s) != EMPTY
        ]

        for source in incoming:
            for destination in outgoing:
                path = concatenate(
                    concatenate(get_edge(source, state), loop),
                    get_edge(state, destination),
                )
                add_edge(source, destination, path)

        for key in list(transitions):
            if state in key:
                del transitions[key]

        states.remove(state)

    return get_edge(new_start, new_final)