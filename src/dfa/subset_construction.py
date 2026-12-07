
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

def subset_construction_steps(nfa: NFA, alphabet=None) -> list[dict]:
    """
    Return step-by-step events generated during subset construction.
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
    steps = [
    {
        "type": "start",
        "state_id": 0,
        "nfa_states": sorted(start_subset),
        "is_accepting": bool(
            start_subset & nfa.accept_states
        ),
    }
]

    while queue:
        current = queue.popleft()
        current_id = subset_to_id[current]

        for group in partitions:
            symbol = group[0]
            destinations = nfa.move(set(current), symbol)

            if not destinations:
                continue

            next_subset = frozenset(
                nfa.epsilon_closure(destinations)
            )

            is_new = next_subset not in subset_to_id

            if is_new:
                next_id = len(subset_to_id)
                subset_to_id[next_subset] = next_id
                queue.append(next_subset)

                steps.append({
                    "type": "state_created",
                    "state_id": next_id,
                    "nfa_states": sorted(next_subset),
                    "is_accepting": bool(
                        next_subset & nfa.accept_states
                    ),
                })

            steps.append({
                "type": "transition_created",
                "source": current_id,
                "symbol_group": list(group),
                "target": subset_to_id[next_subset],
            })

    return steps

