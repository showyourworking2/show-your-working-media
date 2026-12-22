"""SEQ01: recompute every value shown or spoken; check anchors/packaging."""
import sys, os
from sympy import Rational as R, symbols, solve, expand, Integer
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import SEQ01 as S
from common_checks import structure
n = symbols("n")
t = lambda a, d, k: a + (k - 1) * d
# hook / payoff
assert [t(20, 3, k) for k in (1, 2, 3, 4)] == [20, 23, 26, 29]
assert 20 + 25 * 3 == 95 and t(20, 3, 25) == 20 + 24 * 3 == 92 and 24 * 3 == 72 and t(20, 3, 26) == 95
# idea
assert [t(7, 4, k) for k in (1, 2, 3, 4, 5)] == [7, 11, 15, 19, 23] and 11 - 7 == 15 - 11 == 4
assert t(7, 4, 4) == 7 + 3 * 4 == 19 and expand(7 + 4 * (n - 1)) == 4 * n + 3
# example 1
assert [t(50, -7, k) for k in (1, 2, 3, 4)] == [50, 43, 36, 29] and 43 - 50 == -7
assert expand(50 - 7 * (n - 1)) == 57 - 7 * n and 57 - 7 * 20 == -83 and 7 * 20 == 140
assert t(50, -7, 8) == 57 - 56 == 1 and t(50, -7, 9) == 57 - 63 == -6
assert min(k for k in range(1, 30) if t(50, -7, k) < 0) == 9
# graph
assert S.dots(7, 4, 5) == [(1, 7), (2, 11), (3, 15), (4, 19), (5, 23)]
# example 2
a, d = symbols("a d")
assert solve([a + 3 * d - 17, a + 10 * d - 52], [a, d], dict=True) == [{a: 2, d: 5}]
assert 52 - 17 == 35 and 3 * 5 == 15 and expand(2 + 5 * (n - 1)) == 5 * n - 3 and 5 * 11 - 3 == 52 and 5 * 30 - 3 == 147
# tank
assert expand(1800 - 45 * (n - 1)) == 1845 - 45 * n
V = lambda k: t(1800, -45, k)
assert V(10) == 1845 - 450 == 1395 and V(18) == 1035 and V(19) == 990
assert min(k for k in range(1, 60) if V(k) < 1000) == 19
assert S.dots(1800, -45, 20)[-1] == (20, 945) and all(0 <= y <= 2000 for _, y in S.dots(1800, -45, 20))
# exam
assert expand(64 - 6 * (n - 1)) == 70 - 6 * n and 70 - 6 * 15 == -20 and 6 * 15 == 90
assert solve(70 - 6 * n + 50, n) == [20] and t(64, -6, 20) == -50
assert solve(70 - 6 * n - 1, n) == [R(23, 2)] and 70 - 1 == 69
assert [t(2, 5, k) for k in (1, 2, 3, 4)] == [2, 7, 12, 17]
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("SEQ01 check: all values and anchors OK")
