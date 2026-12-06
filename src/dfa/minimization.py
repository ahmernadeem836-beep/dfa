
from collections import deque

from .dfa import DFA


def hopcroft_minimize(dfa: DFA) -> DFA:
    """
    Minimize a DFA using Hopcroft's partition refinement algorithm.

    Missing transitions are treated as transitions to an
    implicit non-accepting dead state. The dead state is
    omitted from the returned partial DFA when possible.

    This implementation currently supports literal character
    transitions, not symbolic CharacterSet transitions.
    """

    for _, symbol in dfa.transitions:
        if not isinstance(symbol, str) or len(symbol) != 1:
            raise NotImplementedError(
                "Hopcroft minimization currently requires literal transitions."
            )

    alphabet = sorted({
        symbol for _, symbol in dfa.transitions
    })

    # Create an implicit dead state.
    dead_state = max(dfa.states, default=-1) + 1
    all_states = set(dfa.states) | {dead_state}

    delta = {}

    for state in all_states:
        for symbol in alphabet:
            if state == dead_state:
                destination = dead_state
            else:
                destination = dfa.transition(state, symbol)

                if destination is None:
                    destination = dead_state

            delta[(state, symbol)] = destination

    # Remove unreachable states.
    reachable = {dfa.start_state}
    queue = deque([dfa.start_state])

    while queue:
        state = queue.popleft()

        for symbol in alphabet:
            destination = delta[(state, symbol)]

            if destination not in reachable:
                reachable.add(destination)
                queue.append(destination)

    accepting = reachable & dfa.accept_states
    non_accepting = reachable - accepting

    partitions = []

    if accepting:
        partitions.append(frozenset(accepting))

    if non_accepting:
        partitions.append(frozenset(non_accepting))

    if not partitions:
        partitions = [frozenset({dfa.start_state})]

    # Hopcroft worklist.
    if len(partitions) == 2:
        worklist = [
            (min(partitions, key=len), symbol)
            for symbol in alphabet
        ]
    else:
        worklist = [
            (partitions[0], symbol)
            for symbol in alphabet
        ]

    while worklist:
        splitter, symbol = worklist.pop()

        predecessors = {
            state
            for state in reachable
            if delta[(state, symbol)] in splitter
        }

        updated_partitions = []

        for block in partitions:
            intersection = block & predecessors
            difference = block - predecessors

            if not intersection or not difference:
                updated_partitions.append(block)
                continue

            left = frozenset(intersection)
            right = frozenset(difference)

            updated_partitions.extend([left, right])

            for index, (old_block, old_symbol) in enumerate(worklist):
                if old_block == block:
                    worklist[index] = (left, old_symbol)
                    worklist.append((right, old_symbol))

            if not any(old_block == block for old_block, _ in worklist):
                smaller = left if len(left) <= len(right) else right

                for alphabet_symbol in alphabet:
                    worklist.append((smaller, alphabet_symbol))

        partitions = updated_partitions

    # Map original states to equivalence classes.
    state_to_block = {}

    for block in partitions:
        for state in block:
            state_to_block[state] = block

    start_block = state_to_block[dfa.start_state]
    dead_block = state_to_block.get(dead_state)

    # Export reachable quotient states with stable BFS IDs.
    block_to_id = {start_block: 0}
    queue = deque([start_block])

    new_states = {0}
    new_accept_states = set()
    new_transitions = {}

    while queue:
        block = queue.popleft()
        current_id = block_to_id[block]

        if block & dfa.accept_states:
            new_accept_states.add(current_id)

        representative = next(iter(block))

        for symbol in alphabet:
            destination = delta[(representative, symbol)]
            destination_block = state_to_block[destination]

            # Keep the result as a partial DFA.
            if dead_block is not None and destination_block == dead_block:
                continue

            if destination_block not in block_to_id:
                new_id = len(block_to_id)
                block_to_id[destination_block] = new_id
                new_states.add(new_id)
                queue.append(destination_block)

            new_transitions[
                (current_id, symbol)
            ] = block_to_id[destination_block]

    return DFA(
        states=new_states,
        start_state=0,
        accept_states=new_accept_states,
        transitions=new_transitions,
    )
