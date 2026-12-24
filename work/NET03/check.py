"""NET03: recompute every value shown or spoken; check planarity, faces, anchors/packaging."""
import sys, os, re, itertools
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import NET03 as S
from common_checks import structure
import networkx as nx

def vef(edges):
    g = nx.Graph(edges); ok, _ = nx.check_planarity(g); assert ok and nx.is_connected(g)
    v, e = g.number_of_nodes(), g.number_of_edges(); return v, e, 2 - v + e
def drawn_faces(svg, edges):
    """Faces of the actual straight-line drawing: no crossings in it, then f = e - v + 1 + components (Euler) with crossings = 0."""
    pos = {m[2]: (int(m[0]), int(m[1])) for m in re.findall(r'<circle cx="(\d+)" cy="(\d+)" r="\d+" fill="#FFFDF5"[^>]*/><text[^>]*>(\w+)</text>', svg)}
    def o(a, b, c): return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])
    cr = 0
    for (a, b), (c, d) in itertools.combinations(edges, 2):
        if {a, b} & {c, d}: continue
        p, q, r, s = pos[a], pos[b], pos[c], pos[d]
        if o(p, q, r)*o(p, q, s) < 0 and o(r, s, p)*o(r, s, q) < 0: cr += 1
    return cr
# K4: drawn with a crossing, then without
assert drawn_faces(S.K4_CROSS, S.K4_EDGES) == 1 and drawn_faces(S.K4_FLAT, S.K4_EDGES) == 0
assert vef(S.K4_EDGES) == S.K4_VEF == (4, 6, 4) and 4 - 6 + 4 == 2
# house
assert drawn_faces(S.HOUSE, S.HOUSE_EDGES) == 0 and vef(S.HOUSE_EDGES) == S.HOUSE_VEF == (5, 7, 4) and 5 - 7 + 4 == 2 and 5 - 7 + 3 == 1
# prism: messy drawing has crossings, flat one none
assert drawn_faces(S.PRISM_MESSY, S.PRISM_EDGES) >= 1 and drawn_faces(S.PRISM_FLAT, S.PRISM_EDGES) == 0
assert vef(S.PRISM_EDGES) == S.PRISM_VEF == (6, 9, 5) and 1 + 3 + 1 == 5 and 6 - 9 + 5 == 2
# example 2
assert S.EX2_V - S.EX2_E + S.EX2_F == 2 and 10 + 7 == 17 and 17 - 2 == 15 == S.EX2_E
# hook: cube graph
assert drawn_faces(S.CUBE, S.CUBE_EDGES) == 0 and vef(S.CUBE_EDGES) == (S.HOOK_V, S.HOOK_E, S.HOOK_F) == (8, 12, 6) and 1 + 4 + 1 == 6
# exam: v = 2 + e - f; realisable (K5 minus 2 edges, then K5 minus 1 edge, both planar)
assert S.EXAM_V == 2 + S.EXAM_E - S.EXAM_F == 5 and S.EXAM_F2 == 2 - 5 + 9 == 6
k5 = list(itertools.combinations("abcde", 2))
assert vef([e for e in k5 if e not in [("a", "b"), ("c", "d")]]) == (5, 8, 5) and vef([e for e in k5 if e != ("a", "b")]) == (5, 9, 6)
structure(S); print("NET03 check: all values and anchors OK")
