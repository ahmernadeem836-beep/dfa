
from dataclasses import dataclass, field

from .character_set import CharacterSet


@dataclass
class NFA:
    """
    Basic NFA representation.

    States are integer IDs.
    Transitions map (source_state, symbol) to destination states.
    None represents an epsilon transition.
    """

    states: set[int]
    start_state: int
    accept_states: set[int]
    transitions: dict[tuple[int, object], set[int]] = field(
        default_factory=dict
    )

    def __post_init__(self):
        if self.start_state not in self.states:
            raise ValueError("Start state must exist in states.")

        if not self.accept_states.issubset(self.states):
            raise ValueError("All accept states must exist in states.")

        for (source, _), destinations in self.transitions.items():
            if source not in self.states:
                raise ValueError(f"Unknown source state: {source}")

            if not destinations.issubset(self.states):
                raise ValueError("Transition contains an unknown destination.")

    def add_transition(self, source: int, symbol, destination: int):
        """Add a transition between two existing states."""
        if source not in self.states or destination not in self.states:
            raise ValueError("Transition states must exist in the NFA.")

        self.transitions.setdefault((source, symbol), set()).add(destination)

    def get_transitions(self, state: int, symbol) -> set[int]:
        """Return destinations for a particular symbol."""
        return set(self.transitions.get((state, symbol), set()))

    def epsilon_closure(self, state_ids: set[int]) -> set[int]:
        """Find all states reachable through epsilon transitions."""
        closure = set(state_ids)
        stack = list(state_ids)

        while stack:
            current = stack.pop()

            for destination in self.get_transitions(current, None):
                if destination not in closure:
                    closure.add(destination)
                    stack.append(destination)

        return closure

    def move(self, state_ids: set[int], symbol) -> set[int]:
        """Find destinations reachable by consuming a symbol."""
        destinations = set()

        for state in state_ids:
            for (source, label), targets in self.transitions.items():
                if source != state or label is None:
                    continue

                if label == symbol:
                    destinations.update(targets)
                elif isinstance(label, CharacterSet) and label.matches(symbol):
                    destinations.update(targets)

        return destinations
