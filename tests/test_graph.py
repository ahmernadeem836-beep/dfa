
from src.dfa.dfa import DFA
from src.dfa.graph import dfa_to_graph
from src.dfa.visualization_adapter import dfa_visualization_data


def sample_dfa():
    return DFA(
        states={0, 1, 2},
        start_state=0,
        accept_states={2},
        transitions={
            (0, "a"): 1,
            (1, "b"): 2,
        },
    )


def test_graph_nodes():
    graph = dfa_to_graph(sample_dfa())

    assert len(graph.nodes) == 3
    assert graph.nodes[0].is_start
    assert graph.nodes[2].is_accepting


def test_graph_edges():
    graph = dfa_to_graph(sample_dfa())

    assert len(graph.edges) == 2
    assert graph.edges[0].source == 0
    assert graph.edges[0].target == 1
    assert graph.edges[0].label == "a"


def test_graph_to_dict():
    data = dfa_visualization_data(sample_dfa())

    assert len(data["nodes"]) == 3
    assert len(data["edges"]) == 2
    assert data["nodes"][0]["is_start"] is True


def test_multiple_accepting_states():
    dfa = DFA(
        states={0, 1, 2},
        start_state=0,
        accept_states={1, 2},
        transitions={},
    )

    graph = dfa_to_graph(dfa)

    accepting_ids = {
        node.id for node in graph.nodes if node.is_accepting
    }

    assert accepting_ids == {1, 2}


def test_empty_transitions():
    dfa = DFA(
        states={0, 1},
        start_state=0,
        accept_states={1},
        transitions={},
    )

    graph = dfa_to_graph(dfa)

    assert len(graph.nodes) == 2
    assert graph.edges == []


def test_graph_node_ordering():
    dfa = DFA(
        states={3, 1, 2, 0},
        start_state=0,
        accept_states={3},
        transitions={},
    )

    graph = dfa_to_graph(dfa)

    assert [node.id for node in graph.nodes] == [0, 1, 2, 3]


def test_graph_edge_ordering():
    dfa = DFA(
        states={0, 1, 2},
        start_state=0,
        accept_states={2},
        transitions={
            (1, "b"): 2,
            (0, "c"): 2,
            (0, "a"): 1,
        },
    )

    graph = dfa_to_graph(dfa)

    assert [
        (edge.source, edge.label, edge.target)
        for edge in graph.edges
    ] == [
        (0, "a", 1),
        (0, "c", 2),
        (1, "b", 2),
    ]
