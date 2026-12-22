"""MAT05: recompute every value shown or spoken; check anchors/packaging."""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import MAT05 as S
from common_checks import structure
from sympy import Matrix as M, symbols, zeros
def adj(names, edges, directed):
    m = zeros(len(names))
    for a, b in edges:
        m[names.index(a), names.index(b)] = 1
        if not directed: m[names.index(b), names.index(a)] = 1
    return m
# communication (two-way radio): P-Q, P-R, Q-R, R-S
C = adj(S.NAMES_C, [("P","Q"),("P","R"),("Q","R"),("R","S")], False)
assert C == M(S.C) and C == C.T and all(C[i, i] == 0 for i in range(4))
assert set(C) <= {0, 1}
assert C**2 == M(S.C2) and (C**2)[0, 3] == 1          # P -> R -> S only
assert C[0, 2] == 1 and C[2, 3] == 1 and C[0, 3] == 0
# dominance: A beat B,C; B beat C,D; C beat D; D beat A
D = adj(S.NAMES_D, [("A","B"),("A","C"),("B","C"),("B","D"),("C","D"),("D","A")], True)
assert D == M(S.D) and D + D.T == M.ones(4, 4) - M.eye(4)   # round robin: each pair played once
tot = lambda m: [sum(m.row(i)) for i in range(4)]
assert tot(D) == S.D_TOT == [2, 2, 1, 1]
assert D**2 == M(S.D2)
assert tot(D**2) == S.D2_TOT == [3, 2, 1, 2] and (D**2).row(0) == M([[0, 0, 1, 2]])
assert tot(D + D**2) == S.SUM_TOT == [5, 4, 2, 3] and 2 + 3 == 5
assert sorted("ABCD", key=lambda n: -S.SUM_TOT["ABCD".index(n)]) == list("ABDC")
assert D[1, 3] == 1 and D[0, 1] == 1                  # A -> B -> D two-step win
assert D[2, 3] == 1 and D[3, 2] == 0                  # mistake 1: C beat D
# A's beaten opponents' wins (2 + 1) exceed B's (1 + 1): 'stronger players'
assert 2 + 1 == tot(D**2)[0] and 1 + 1 == tot(D**2)[1]
# permutation
P = M(S.PERM); T, A, R = symbols("T A R")
assert all(sum(P.row(i)) == 1 and sum(P.col(i)) == 1 for i in range(3)) and set(P) <= {0, 1}
assert P * M([T, A, R]) == M([A, R, T])
assert M([[T, A, R]]) * P == M([[R, T, A]])            # right multiplication reorders columns
# exam (one-way): W->X, W->Z, X->Y, Y->W, Y->Z, Z->X
E = adj(S.NAMES_E, [("W","X"),("W","Z"),("X","Y"),("Y","W"),("Y","Z"),("Z","X")], True)
assert E == M(S.E)
w, x, y, z = 0, 1, 2, 3
assert list(E.row(y)) == [1, 0, 0, 1] and list(E.col(x)) == [1, 0, 0, 1]
assert (E**2)[y, x] == 2 and E[y, w] and E[w, x] and E[y, z] and E[z, x]
assert list(E.row(x)) == [0, 0, 1, 0] and list(E.col(w)) == [0, 0, 1, 0]
assert E[x, w] == 0 and (E**2)[x, w] == 1 and E[x, y] and E[y, w]
structure(S); print("MAT05 check: all values and anchors OK")
