import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
from itertools import combinations
import NET11 as S
R = Rational
from hung import *
b, p = brute(S.T0); assert b == 288 and p == [tuple(S.PICK)]
r, c = red(S.T0); assert r == S.T1 and c == S.T2 and [min(x) for x in zip(*r)] == [9, 13, 6, 0] and [min(x) for x in S.T0] == [59, 63, 70, 67]
k = cover(c); assert k == [(("r", 2), ("r", 3), ("c", 3))]; m, a = adjust(c, k[0]); assert m == 1 and a == S.T3 and len(cover(a)[0]) == 4 and all(a[i][S.PICK[i]] == 0 for i in range(4))
assert all(S.T0[0][j] < S.T0[i][j] for i in (1, 2, 3) for j in range(4))
u, t = set(), 0
for j in range(4): i = min((i for i in range(4) if i not in u), key=lambda i: S.T0[i][j]); u.add(i); t += S.T0[i][j]
assert t == 294
M = [[8, 19, 20], [14, 10, 15], [8, 17, 19]]; assert brute(M, max) == (52, [(1, 0, 2)]); n = [[20-x for x in q] for q in M]; assert n == [[12, 1, 0], [6, 10, 5], [12, 3, 1]]
r, c = red(n); assert [min(x) for x in n] == [0, 5, 1] and [min(x) for x in zip(*r)] == [1, 1, 0] and c == [[11, 0, 0], [0, 4, 0], [10, 1, 0]] and len(cover(c)[0]) == 3
b, p = brute(S.XM); assert b == 25 and p == [(2, 0, 3, 1)]; r, c = red(S.XM); assert c == S.XC and [min(x) for x in S.XM] == [9, 7, 3, 3] and [min(x) for x in zip(*r)] == [1, 0, 0, 1]
k = cover(c); assert (("r", 0), ("r", 1), ("c", 1)) in k and len(k[0]) == 3; m, a = adjust(c, (("r", 0), ("r", 1), ("c", 1))); assert m == 1 and a == S.XD
structure(S); print("NET11 check: OK")
