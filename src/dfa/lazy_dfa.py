
from .nfa import NFA


class LazyDFA:
    """
    On-demand DFA simulation backed by an NFA.

    Only encountered states and transitions are computed and cached.
    """

    def __init__(self, nfa: NFA):
        self.nfa = nfa

        self.start_subset = frozenset(
            nfa.epsilon_closure({nfa.start_state})
        )

        self.state_ids = {self.start_subset: 0}

        self.transition_cache = {}

        self.accepting_states = set()

        if self.start_subset & nfa.accept_states:
            self.accepting_states.add(0)

    @property
    def states(self):
        return set(self.state_ids.values())

    @property
    def transition_count(self):
        return len(self.transition_cache)

    def get_state_id(self, subset):
        """Get or assign a stable integer ID to an NFA subset."""
        subset = frozenset(subset)

        if subset not in self.state_ids:
            state_id = len(self.state_ids)
            self.state_ids[subset] = state_id

            if subset & self.nfa.accept_states:
                self.accepting_states.add(state_id)

        return self.state_ids[subset]

    def transition(self, current_subset, symbol):
        """Calculate a transition only when it is first requested."""
        current_subset = frozenset(current_subset)

        key = (current_subset, symbol)

        if key not in self.transition_cache:
            destinations = self.nfa.move(
                set(current_subset),
                symbol,
            )

            next_subset = frozenset(
                self.nfa.epsilon_closure(destinations)
            )

            self.get_state_id(next_subset)
            self.transition_cache[key] = next_subset

        return self.transition_cache[key]

    def accepts(self, input_string: str) -> bool:
        """Match a string using on-demand DFA transitions."""
        current_subset = self.start_subset

        for symbol in input_string:
            current_subset = self.transition(
                current_subset,
                symbol,
            )

        return bool(current_subset & self.nfa.accept_states)
