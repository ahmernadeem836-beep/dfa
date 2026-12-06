
from .dfa import DFA
from .nfa import NFA
from .subset_construction import subset_construction


def reverse_dfa(dfa: DFA) -> NFA:
    """
    Reverse a DFA and convert it into an NFA.

    Original accepting states become the new start
    through epsilon transitions.

    Original start state becomes the new accepting state.
    """

    for _, symbol in dfa.transitions:
        if not isinstance(symbol, str) or len(symbol) != 1:
            raise NotImplementedError(
                "Brzozowski minimization currently requires literal transitions."
            )

    new_start = max(dfa.states, default=-1) + 1
    states = set(dfa.states) | {new_start}

    transitions = {}

    # Reverse every original transition.
    for (source, symbol), destination in dfa.transitions.items():
        transitions.setdefault((destination, symbol), set()).add(source)

    # Original accepting states become reachable from new start.
    for accept_state in dfa.accept_states:
        transitions.setdefault((new_start, None), set()).add(accept_state)

    return NFA(
        states=states,
        start_state=new_start,
        accept_states={dfa.start_state},
        transitions=transitions,
    )


def brzozowski_minimize(dfa: DFA) -> DFA:
    """
    Minimize a DFA using Brzozowski's double-reversal algorithm.

    DFA -> Reverse NFA -> DFA -> Reverse NFA -> Minimal DFA
    """

    alphabet = {
        symbol
        for _, symbol in dfa.transitions
    }

    reversed_nfa = reverse_dfa(dfa)
    first_dfa = subset_construction(reversed_nfa, alphabet)

    reversed_again_nfa = reverse_dfa(first_dfa)
    minimized_dfa = subset_construction(reversed_again_nfa, alphabet)

    return minimized_dfa
