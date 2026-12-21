"""STA11: recompute with sympy; check anchors/packaging."""
import sys, os
from sympy import Rational as R
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import STA11 as S
from common_checks import structure
D = lambda s: R(s)
# example 1
b = D("0.8") * 9 / 3; a = 50 - b * 12
assert b == D("2.4") and a == D("21.2")
# example 2 raw data
x = [2, 4, 5, 6, 8]; y = [30, 41, 45, 52, 62]
mx, my = R(sum(x), 5), R(sum(y), 5)
sxy = sum((p - mx) * (q - my) for p, q in zip(x, y)); sxx = sum((p - mx) ** 2 for p in x)
b2 = sxy / sxx; a2 = my - b2 * mx
assert (mx, my) == (5, 46) and b2 == D("5.35") and a2 == D("19.25")
assert all(a2 + b2 * p != q for p, q in zip(x, y))          # line hits no data point
assert a2 + b2 * 5 == 46
# example 3
assert a2 + b2 * 7 == D("56.7") and b2 * 7 == D("37.45") and a2 + b2 * 20 == D("126.25")
# exam
b3 = D("-0.85") * 4 / 2; a3 = 18 - b3 * 6
assert b3 == D("-1.7") and a3 == D("28.2") and a3 + b3 * 4 == D("21.4") and D("1.7") * 6 == D("10.2")
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("STA11 check: all values and anchors OK")
