"""NET06: shortest paths, labels, routes, anchors/packaging."""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import NET06 as S
from common_checks import structure
import networkx as nx
def G(w): g = nx.Graph(); g.add_weighted_edges_from(w); return g
g = G(S.G_W)
assert nx.single_source_dijkstra_path_length(g, "S") == S.LABELS
assert list(nx.all_shortest_paths(g, "S", "T", weight="weight")) == [list(S.SHORTEST)]
W = lambda g, r: sum(g[a][b]["weight"] for a, b in zip(r, r[1:]))
assert W(g, "SBDT") == 15 and W(g, S.SHORTEST) == 13
assert min(len(p) - 1 for p in nx.all_simple_paths(g, "S", "T")) == 3
assert min(W(g, p) for p in nx.all_simple_paths(g, "S", "T") if len(p) == 4) == 15
i = G(S.I_W)
assert {"".join(p): W(i, p) for p in nx.all_simple_paths(i, "P", "T")} == S.I_ROUTES
x = G(S.X_W)
assert list(nx.all_shortest_paths(x, "A", "E", weight="weight")) == [list("ACBDE")] and W(x, "ACBDE") == 10
d = nx.single_source_dijkstra_path_length(x, "A"); assert (d["C"], d["B"], d["D"], d["E"]) == (3, 5, 9, 10)
x.remove_edge("C", "B")
d = nx.single_source_dijkstra_path_length(x, "A"); assert (d["B"], d["C"], d["D"], d["E"]) == (7, 3, 11, 12)
assert sorted("".join(p) for p in nx.all_shortest_paths(x, "A", "E", weight="weight")) == ["ABDE", "ACDE"]
structure(S); print("NET06 check: all values and anchors OK")
