from src.graph_generator import generate_graph

def test_graph():
    g = generate_graph(10)
    assert g.shape == (10,10)