"""NET02: recompute every value shown or spoken; check anchors/packaging."""
import sys, os, itertools
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import NET02 as S
from common_checks import structure
from sympy import Matrix

def walks(adj, names, a, b, n):
    """Brute-force count of walks of length n from a to b (multiple edges counted separately)."""
    i = names.index(a); cnt = 0
    for mid in itertools.product(range(len(names)), repeat=n - 1):
        seq = (i,) + mid + (names.index(b),); w = 1
        for u, v in zip(seq, seq[1:]): w *= adj[u][v]
        cnt += w
    return cnt
def from_edges(names, edges, directed=False):
    M = [[0]*len(names) for _ in names]
    for a, b in edges:
        M[names.index(a)][names.index(b)] += 1
        if not directed: M[names.index(b)][names.index(a)] += 1
    return M
# hook: K4
T = Matrix(S.T); assert S.T == from_edges(S.NAMES_T, [("A","B"),("A","C"),("A","D"),("B","C"),("B","D"),("C","D")])
assert T**2 == Matrix(S.T2) and (T**3)[0, 3] == 7 == walks(S.T, S.NAMES_T, "A", "D", 3)
assert sum(a*b for a, b in zip(S.T2[0], [r[3] for r in S.T])) == 3 + 2 + 2 + 0 == 7
# listed walks are exactly the 7
lst = ["ABAD", "ABCD", "ACAD", "ACBD", "ADAD", "ADBD", "ADCD"]
allw = ["A" + "".join(m) + "D" for m in itertools.product("ABCD", repeat=2) if all(x != y for x, y in zip("A" + "".join(m) + "D", ("".join(m) + "D")))]
assert sorted(allw) == lst
# graph to matrix
G = Matrix(S.G); assert S.G == from_edges(S.NAMES_G, [("P","Q"),("P","R"),("Q","R"),("Q","R"),("R","S")])
assert G == G.T and all(G[i, i] == 0 for i in range(4)) and [sum(r) for r in S.G] == S.G_DEG == [2, 3, 4, 1]
assert S.G[0][1] == 1 and S.G[1][2] == 2
# digraph
D = Matrix(S.D); assert S.D == from_edges(S.NAMES_D, [("J","K"),("J","L"),("K","L"),("L","J"),("L","M"),("M","K")], True)
assert D != D.T and S.D[0] == [0, 1, 1, 0] and S.D[1][0] == 0
assert [sum(r) for r in S.D] == S.D_OUT and [sum(c) for c in zip(*S.D)] == S.D_IN == [1, 2, 2, 1] and sum(S.D_OUT) == sum(S.D_IN) == 6
# matrix to graph
Hm = Matrix(S.H); assert Hm == Hm.T and S.H[0][1] == 2 and S.H[0][2] == 1 and S.H[1][2] == 0 and sum(map(sum, S.H)) == 6 == 2*3
assert S.H == from_edges(S.NAMES_H, [("A","B"),("A","B"),("A","C")])
# counting walks
assert (G**2)[1, 3] == 2 == walks(S.G, S.NAMES_G, "Q", "S", 2) and 1*0 + 0*0 + 2*1 + 0*0 == 2
# mistakes
assert (G**2)[1, 2] == 1 == walks(S.G, S.NAMES_G, "Q", "R", 2) and S.G[1][2]**2 == 4
# exam
E = Matrix(S.E); assert S.E == from_edges(S.NAMES_E, [("A","B"),("A","D"),("B","C"),("B","D"),("C","A"),("D","C")], True)
assert [r[2] for r in S.E] == [0, 1, 0, 1] and sum(r[2] for r in S.E) == 2
assert list(E.row(0)) == [0, 1, 0, 1] and (E**2)[0, 2] == 2 == walks(S.E, S.NAMES_E, "A", "C", 2)
assert list((E**2).row(2)) == [0, 1, 0, 1] and (E**3)[2, 2] == 2 == walks(S.E, S.NAMES_E, "C", "C", 3)
structure(S); print("NET02 check: all values and anchors OK")
