"""STA12: recompute with sympy; check anchors/packaging."""
import sys, os
from sympy import Rational as R, sqrt, N
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import STA12 as S
from common_checks import structure
D = lambda s: R(s)
a, b = D("19.25"), D("5.35")
x = [2, 4, 5, 6, 8]; y = [30, 41, 45, 52, 62]
res = [yy - (a + b * xx) for xx, yy in zip(x, y)]
assert res == [D("0.05"), D("0.35"), D(-1), D("0.65"), D("-0.05")], res
assert sum(res) == 0
assert 45 - (a + b * 5) == -1 and a + b * 5 == 46
assert D("0.05") + D("0.35") == D("0.4") and D("0.4") - 1 == D("-0.6") and D("-0.6") + D("0.65") == D("0.05")
# example 3
xs = [1, 2, 3, 4, 5, 6]; ys = [2, 5, 10, 17, 26, 37]
mx, my = R(sum(xs), 6), R(sum(ys), 6)
sxy = sum((p - mx) * (q - my) for p, q in zip(xs, ys)); sxx = sum((p - mx) ** 2 for p in xs); syy = sum((q - my) ** 2 for q in ys)
b3 = sxy / sxx; a3 = my - b3 * mx
assert b3 == 7
r = sxy / sqrt(sxx * syy)
assert abs(float(N(r)) - 0.98) < 0.005, float(N(r))
res3 = [q - (a3 + b3 * p) for p, q in zip(xs, ys)]
assert [round(float(v), 1) for v in res3] == [3.3, -0.7, -2.7, -2.7, -0.7, 3.3]
assert sum(res3) == 0
sg = [v > 0 for v in res3]; assert sg == [True, False, False, False, False, True]
# exam
assert 3 + 2 * 5 == 13 and 11 - 13 == -2
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("STA12 check: all values and anchors OK")
