"""STA17: recompute every value shown or spoken; check anchors/packaging."""
import sys, os
import numpy as np
from sympy import Rational as R
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import STA17 as S
from common_checks import structure
D = lambda x: R(str(x))
assert sum(S.Y1) == 200 and sum(S.Y2) == 240
p1, p2 = [R(v, 50) for v in S.Y1], [R(v, 60) for v in S.Y2]
assert p1 == [D(x) for x in S.P1] and p2 == [D(x) for x in S.P2]
si = [(a + b) / 2 for a, b in zip(p1, p2)]
assert si == [D(x) for x in S.SI] and sum(si) == 4
assert (D("1.775") - 1) * 100 == D("77.5") and (1 - D("0.45")) * 100 == 55
w, s = R(105) / si[2], R(54) / si[3]
assert abs(w - D("59.2")) < D("0.05") and s == 60 and s > w
des = [float(R(v) / si[i % 4]) for i, v in enumerate(S.Y1 + S.Y2)]
assert np.allclose(des, S.DES)
m, c = np.polyfit(range(1, 9), des, 1); assert round(m, 1) == 2.2 and round(c) == 45      # least squares line (rounded)
t = 8 + 3; d = 45 + D("2.2") * t; assert D("2.2") * t == D("24.2") and d == D("69.2")
assert round(float(d * si[2])) == 123
q4 = 4 - (D("1.3") + D("0.8") + D("0.7")); assert q4 == D("1.2") and 4 - q4 == D("2.8")
assert R(56000) / D("0.7") == 80000 and 72 + D("1.5") * 12 == 90 and 90 * q4 == 108 and 2 * 4 + 4 == 12
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("STA17 check: all values and anchors OK")
