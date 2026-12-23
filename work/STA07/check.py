"""STA07: recompute every value shown or spoken; check anchors/packaging."""
import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import STA07 as S
from common_checks import structure
from sympy import Rational as R
z = lambda x, m, s: R(x - m, s)
assert z(72, 60, 8) == R(3, 2) and z(80, 74, 10) == R(3, 5) and z(72, 60, 8) > z(80, 74, 10)
ph = lambda t: 0.5 * (1 + math.erf(t / math.sqrt(2)))
for k, p in ((1, .68), (2, .95), (3, .997)): assert abs(ph(k) - ph(-k) - p) < 0.005
for lab, m, s in ((S.HEIGHTS, 170, 6), (S.BATT, 50, 4)): assert [int(x) for x in lab] == [m + k*s for k in range(-3, 4)]
assert z(164, 170, 6) == -1 and z(182, 170, 6) == 2
assert R(68, 2) == 34 and R(95, 2) == R(475, 10) and 34 + 47.5 == 81.5
assert 50 - 34 == 16 and 170 + 6 == 176
assert z(46, 50, 4) == -1 and z(58, 50, 4) == 2 and (100 - 95) / 2 == 2.5 and R(25, 1000) * 2000 == 50
assert 50 + R(-3, 2) * 4 == 44
structure(S); print("STA07 check: all values and anchors OK")
