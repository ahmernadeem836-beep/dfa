
from .dfa import DFA
from .graph import dfa_to_graph


def dfa_visualization_data(dfa: DFA) -> dict:
    """
    Convert DFA into Visual Explorer compatible graph data.
    """
    return dfa_to_graph(dfa).to_dict()


def subset_state_data(subset_to_id: dict) -> list[dict]:
    """
    Convert subset construction mapping into visualization states.
    """
    return [
        {
            "id": state_id,
            "label": f"q{state_id}",
            "nfa_states": sorted(subset),
        }
        for subset, state_id in sorted(
            subset_to_id.items(),
            key=lambda item: item[1],
        )
    ]
