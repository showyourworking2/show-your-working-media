"""NET01: recompute every value shown or spoken; check anchors/packaging."""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import NET01 as S
from common_checks import structure
from sympy import Rational, binomial
import networkx as nx

def degrees(names, edges, loops=()):
    d = {n: 0 for n in names}
    for e in edges: d[e[0]] += 1; d[e[1]] += 1
    for n in loops: d[n] += 2
    return d
# hook
assert sum(S.HOOK_DEG) == 11 and sum(S.HOOK_DEG) % 2 == 1 and sum(x % 2 for x in S.HOOK_DEG) == 3
assert not nx.is_valid_degree_sequence_havel_hakimi(S.HOOK_DEG) and not nx.is_graphical(S.HOOK_DEG, method="eg")
# G1
d = degrees(S.G1_POS, S.G1_EDGES, [l[0] for l in S.G1_LOOPS])
assert d == S.G1_DEG and len(S.G1_EDGES) + len(S.G1_LOOPS) == S.G1_E == 6
assert sum(d.values()) == 12 == 2 * S.G1_E and 2 + 4 + 2 + 4 + 0 == 12 and 2 + 2 == d["D"]
assert sum(1 for e in S.G1_EDGES if {e[0], e[1]} == {"B", "D"}) == 2
# types
def K(n): return n * (n - 1) // 2
assert K(4) == S.K4_E == 6 == binomial(4, 2) and K(5) == S.K5_E == 10 and K(6) == S.K6_E == 15 and 5 * 4 == 20 and 6 * 5 == 30
assert S.K4.count("<line") == 6 and S.BIP.count("<line") == 6 and S.SIMPLE.count("<line") == 4
g = nx.Graph([(a, b) for a in "AB" for b in "XYZ"]); assert nx.is_bipartite(g)
# table -> network
assert [S.DIST_DEG[t] for t in S.TOWNS] == [sum(1 for e in S.DIST if t in e) for t in S.TOWNS] == [2, 3, 3, 2, 2]
assert sum(S.DIST.values()) == S.DIST_TOTAL == 12 + 8 + 5 + 9 + 14 + 6 == 54
assert S.DIST[("P", "Q")] == 12 and S.DIST[("P", "R")] == 8 and S.DIST[("Q", "R")] == 5 and S.DIST[("Q", "S")] == 9 and S.DIST[("R", "T")] == 14 and S.DIST[("S", "T")] == 6
assert S.ROADS.count("<line") == 6
# map -> network
d = degrees(S.STATE_DEG, S.BORDERS)
assert d == S.STATE_DEG and len(S.BORDERS) == 10 and sum(d.values()) == 20 == 2 * 10
assert [S.STATE_DEG[k] for k in ["WA", "NT", "SA", "QLD", "NSW", "VIC", "ACT", "TAS"]] == [2, 3, 5, 3, 4, 2, 1, 0]
# exam
assert K(6) == 15 and 6 * 5 == 30 == 2 * 15 and S.K6_DEG == 6 - 1 and S.EXAM_SUM == 7 * 3 == 21 and 21 % 2 == 1
assert not nx.is_graphical([3] * 7)
structure(S); print("NET01 check: all values and anchors OK")
