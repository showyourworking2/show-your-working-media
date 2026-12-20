"""FIN02: recompute with sympy; check anchors/packaging."""
import sys, os
from sympy import Rational as R, Piecewise, Symbol
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import FIN02 as S
from common_checks import structure
def tax(x):
    x = R(x)
    if x <= 18200: return R(0)
    if x <= 45000: return R(16,100)*(x-18200)
    if x <= 135000: return R(4288) + R(30,100)*(x-45000)
    if x <= 190000: return R(31288) + R(37,100)*(x-135000)
    raise ValueError
assert tax(45000) == 4288 and tax(135000) == 31288 and tax(190000) == 51638          # table bases are consistent
med = lambda x: R(2,100)*x
# hook / back to hook
assert R(30,100)*50000 == 15000 and tax(50000) == 5788 and tax(50000) < 6000
assert R(30,100)*5000 == 1500 and med(50000) == 1000 and tax(50000)+med(50000) == 6788
assert R(2,100)*5788 != 1000
# example 1
t = 68500-2300; assert t == 66200 and t-45000 == 21200 and R(30,100)*21200 == 6360
assert tax(t) == 10648 and med(t) == 1324 and tax(t)+med(t) == 11972
# example 2
assert 38000-18200 == 19800 and tax(38000) == 3168 and med(38000) == 760 and tax(38000)+med(38000) == 3928
assert 3928-3650 == 278
# exam
g = (1150+45)*52; assert 1150+45 == 1195 and g == 62140
t = g-1640; assert t == 60500 and t-45000 == 15500
assert tax(t) == 8938 and med(t) == 1210 and tax(t)+med(t) == 10148
assert 200*52 == 10400 and 10400-10148 == 252
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("FIN02 check: all values and anchors OK")
