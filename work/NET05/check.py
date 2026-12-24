"""NET05: degrees, Euler/Hamilton claims, anchors/packaging."""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import NET05 as S
from common_checks import structure
import networkx as nx
def M(es): return nx.MultiGraph([(e[0], e[1]) for e in es])
def deg(es): return dict(M(es).degree())
def euler_trail(es, r):
    left = sorted(tuple(sorted(e[:2])) for e in es)
    assert sorted(tuple(sorted(p)) for p in zip(r, r[1:])) == left, r
def ham_cycle(es, r, pos):
    E = {frozenset(e[:2]) for e in es}
    assert r[0] == r[-1] and sorted(r[:-1]) == sorted(pos) and all(frozenset(p) in E for p in zip(r, r[1:]))
assert deg(S.H_EDGES) == {"A": 3, "B": 3, "C": 4, "D": 4, "E": 2} and len(S.H_EDGES) == 8
euler_trail(S.H_EDGES, S.H_TRAIL); assert (S.H_TRAIL[0], S.H_TRAIL[-1]) == ("A", "B")
assert not nx.has_eulerian_path(M(S.H_EDGES), source="E")
assert deg(S.C_EDGES) == {"A": 4, "B": 2, "C": 2, "D": 2, "E": 2}
euler_trail(S.C_EDGES, S.C_CIRCUIT); assert S.C_CIRCUIT[0] == S.C_CIRCUIT[-1]
assert deg(S.K_EDGES) == {"N": 3, "I": 5, "S": 3, "E": 3} and len(S.K_EDGES) == 7 and not nx.has_eulerian_path(M(S.K_EDGES))
ham_cycle(S.M_EDGES, S.M_CYCLE, S.M_POS)
assert deg(S.X_EDGES) == {"A": 2, "B": 4, "C": 2, "D": 3, "E": 3}
euler_trail(S.X_EDGES, S.X_TRAIL); assert (S.X_TRAIL[0], S.X_TRAIL[-1]) == ("D", "E")
assert nx.is_eulerian(M(S.X_EDGES + [("D", "E")]))
ham_cycle(S.X_EDGES, S.X_CYCLE, S.X_POS)
structure(S); print("NET05 check: all values and anchors OK")
