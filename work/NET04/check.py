"""NET04: classify every route shown, check bridges/connectivity, anchors/packaging."""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import NET04 as S
from common_checks import structure
import networkx as nx

def classify(route, edges):
    E = {frozenset(e) for e in edges}
    steps = [frozenset(p) for p in zip(route, route[1:])]
    assert all(s in E for s in steps), route                     # it is a walk
    closed = route[0] == route[-1]
    erep = len(set(steps)) < len(steps)
    inner = route[:-1] if closed else route
    vrep = len(set(inner)) < len(inner)
    if erep: return "walk"
    if not vrep: return "cycle" if closed and len(steps) >= 3 else "path"
    return "circuit" if closed else "trail"
for r, name in S.ROUTES.items(): assert classify(r, S.G_EDGES) == name, (r, name)
for r, name in S.X_ROUTES.items(): assert classify(r, S.X_EDGES) == name, (r, name)
assert len("ABCAB") - 1 == 4 and len("ABCADEA") - 1 == 6 and len(set("BCADEF")) == 6
g = nx.Graph(S.G_EDGES); x = nx.Graph(S.X_EDGES)
assert nx.is_connected(g) and nx.is_connected(x)
assert {frozenset(b) for b in nx.bridges(g)} == {frozenset(b) for b in S.G_BRIDGES}
assert {frozenset(b) for b in nx.bridges(x)} == {frozenset(b) for b in S.X_BRIDGES}
h = g.copy(); h.remove_edge("A", "D"); assert nx.has_path(h, "A", "D") and nx.shortest_path(h, "A", "D") == ["A", "E", "D"]
h = g.copy(); h.remove_edge("E", "F"); assert not nx.is_connected(h) and list(h.neighbors("F")) == []
h = x.copy(); h.remove_edge("S", "T"); assert not nx.is_connected(h)
for e in x.edges():                                             # every other edge lies on a cycle
    if frozenset(e) != frozenset(("S", "T")): assert any(set(e) <= set(c) for c in nx.cycle_basis(x))
structure(S); print("NET04 check: all values and anchors OK")
