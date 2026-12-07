
from dataclasses import dataclass, field
from .dfa import DFA


@dataclass
class GraphNode:
    id: int
    label: str
    is_start: bool = False
    is_accepting: bool = False


@dataclass
class GraphEdge:
    source: int
    target: int
    label: str


@dataclass
class DFAGraph:
    nodes: list[GraphNode] = field(default_factory=list)
    edges: list[GraphEdge] = field(default_factory=list)

    def to_dict(self):
        return {
            "nodes": [
                {
                    "id": node.id,
                    "label": node.label,
                    "is_start": node.is_start,
                    "is_accepting": node.is_accepting,
                }
                for node in self.nodes
            ],
            "edges": [
                {
                    "source": edge.source,
                    "target": edge.target,
                    "label": edge.label,
                }
                for edge in self.edges
            ],
        }


def dfa_to_graph(dfa: DFA) -> DFAGraph:
    graph = DFAGraph()

    for state in sorted(dfa.states):
        graph.nodes.append(
            GraphNode(
                id=state,
                label=f"q{state}",
                is_start=(state == dfa.start_state),
                is_accepting=(state in dfa.accept_states),
            )
        )

    for (source, symbol), target in sorted(
        dfa.transitions.items(),
        key=lambda item: (item[0][0], str(item[0][1])),
    ):
        graph.edges.append(
            GraphEdge(source, target, str(symbol))
        )

    return graph
