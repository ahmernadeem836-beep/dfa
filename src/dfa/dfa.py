
from dataclasses import dataclass, field

from .character_set import CharacterSet


@dataclass
class DFA:
    """Deterministic Finite Automaton with symbolic transitions."""

    states: set[int]
    start_state: int
    accept_states: set[int]
    transitions: dict[tuple[int, object], int] = field(
        default_factory=dict
    )

    def __post_init__(self):
        if self.start_state not in self.states:
            raise ValueError("Start state must exist.")

        if not self.accept_states.issubset(self.states):
            raise ValueError("Accept states must exist.")

        for (source, symbol), destination in self.transitions.items():
            if source not in self.states or destination not in self.states:
                raise ValueError("Transition references an unknown state.")

            if not isinstance(symbol, (str, CharacterSet)):
                raise ValueError("Invalid transition label.")

            if isinstance(symbol, str) and len(symbol) != 1:
                raise ValueError("Literal symbols must be single characters.")

    def add_transition(self, source: int, symbol, destination: int):
        """Add a transition with a literal or character-set label."""

        if source not in self.states or destination not in self.states:
            raise ValueError("Transition states must exist.")

        if isinstance(symbol, str) and len(symbol) != 1:
            raise ValueError("Literal symbols must be single characters.")

        if not isinstance(symbol, (str, CharacterSet)):
            raise ValueError("Invalid transition label.")

        key = (source, symbol)

        if key in self.transitions and self.transitions[key] != destination:
            raise ValueError("Conflicting DFA transition.")

        self.transitions[key] = destination

    def transition(self, state: int, symbol: str):
        """Find the matching outgoing transition."""

        destinations = set()

        for (source, label), destination in self.transitions.items():
            if source != state:
                continue

            if label == symbol:
                destinations.add(destination)
            elif isinstance(label, CharacterSet) and label.matches(symbol):
                destinations.add(destination)

        if len(destinations) > 1:
            raise ValueError("Overlapping transitions are not deterministic.")

        return next(iter(destinations), None)

    def accepts(self, input_string: str) -> bool:
        """Check whether the DFA accepts an input string."""

        current_state = self.start_state

        for symbol in input_string:
            next_state = self.transition(current_state, symbol)

            if next_state is None:
                return False

            current_state = next_state

        return current_state in self.accept_states
