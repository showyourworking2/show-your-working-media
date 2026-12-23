"""STA14: recompute every value shown or spoken; check anchors/packaging."""
import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import STA14 as S
from common_checks import structure
from sympy import Rational as R

assert S.Y1 == [5 + 2*x*x for x in S.X1] and [x*x for x in S.X1] == [1, 4, 9, 16, 25]
assert [20 + 30*round(math.log10(x)) for x in S.X2] == S.Y2 and [round(math.log10(x)) for x in S.X2] == [0, 1, 2, 3]
assert all(3 + R(40, x) == y for x, y in zip(S.X3, S.Y3))
assert [float(R(1, x)) for x in S.X3] == [1, .5, .25, .2, .125]
assert R(43 - 23, 1) / (1 - R(1, 2)) == 40 and 43 - 40 == 3 and 3 + R(40, 10) == 7
assert 5 + 2*6**2 == 77 and 10**2 == 100
d = lambda v: [b - a for a, b in zip(v, v[1:])]
assert all(i > 0 for i in d(d(S.Y1)))  # concave up, increasing
structure(S); print("STA14 check: all values and anchors OK")
