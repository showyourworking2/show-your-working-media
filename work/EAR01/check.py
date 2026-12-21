"""EAR01: recompute every value shown or spoken; check anchors/packaging."""
import sys, os
from sympy import Rational as R, pi, cos, N
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import EAR01 as S
from common_checks import structure
k = R("111.2"); c = lambda d: cos(R(d) * pi / 180)
assert round(float(2 * pi * 6371 / 360), 1) == 111.2
assert 149 - 139 == 10 and k * 10 == 1112
d = float(k * c(35) * 10); assert round(d) == 911 and 200 < 1112 - d < 205
assert 43 - 19 == 24 and k * 24 == R("2668.8") and 12 + 34 == 46 and k * 46 == R("5115.2")
assert round(float(cos(35)), 3) == -0.904 and round(float(c(35)), 3) == 0.819 and c(0) == 1
assert 153 - 114 == 39 and round(float(k * c(28) * 39)) == 3829 and R(4448) / k == 40 and 40 - 28 == 12
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("EAR01 check: all values and anchors OK")
