
from collections import deque

from .dfa import DFA
from .nfa import NFA
from .character_set import CharacterSet
from .alphabet_partition import build_alphabet_partition


def subset_construction(nfa: NFA, alphabet=None) -> DFA:
    """
    Convert an NFA into a DFA using subset construction.

    Supports literal symbols and finite CharacterSet transitions.
    Negated CharacterSet transitions require an explicit alphabet.
    """

    labels = {
        symbol
        for _, symbol in nfa.transitions
        if symbol is not None
    }

    partitions = build_alphabet_partition(labels, alphabet)

    start_subset = frozenset(
        nfa.epsilon_closure({nfa.start_state})
    )

    subset_to_id = {start_subset: 0}
    queue = deque([start_subset])

    states = {0}
    accept_states = set()
    transitions = {}

    while queue:
        current_subset = queue.popleft()
        current_id = subset_to_id[current_subset]

        if current_subset & nfa.accept_states:
            accept_states.add(current_id)

        for group in partitions:
            representative = group[0]

            destinations = nfa.move(
                set(current_subset),
                representative,
            )

            if not destinations:
                continue

            next_subset = frozenset(
                nfa.epsilon_closure(destinations)
            )

            if next_subset not in subset_to_id:
                new_id = len(subset_to_id)
                subset_to_id[next_subset] = new_id
                states.add(new_id)
                queue.append(next_subset)

            destination_id = subset_to_id[next_subset]

            for char in group:
                transitions[(current_id, char)] = destination_id

    return DFA(
        states=states,
        start_state=0,
        accept_states=accept_states,
        transitions=transitions,
    )
