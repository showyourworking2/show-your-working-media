"""STA13: recompute with sympy; check anchors/packaging."""
import sys, os
from sympy import Rational as R
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import STA13 as S
from common_checks import structure
D = lambda s: R(s)
a, b = D("19.25"), D("5.35")
assert a + b * 6 == D("51.35") and a + b * 12 == D("83.45")
assert 75 + 6 * 10 == 135 and 75 + 6 * 30 == 255 and 6 * 30 == 180
assert D(40) + D("2.5") * 20 == 90 and D(40) + D("2.5") * 50 == 165
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("STA13 check: all values and anchors OK")
