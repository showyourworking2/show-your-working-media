"""STA10: recompute with sympy; check anchors/packaging."""
import sys, os
from sympy import Rational as R, sqrt
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import STA10 as S
from common_checks import structure
D = lambda s: R(s)
assert D("0.9")**2 == D("0.81")
# example 1: Pearson r
x = [1,2,3,4,5,6,7]; y = [48,55,53,62,60,71,70]
n = 7; mx = R(sum(x), n); my = R(sum(y), n)
sxy = sum((a-mx)*(b-my) for a, b in zip(x, y)); sxx = sum((a-mx)**2 for a in x); syy = sum((b-my)**2 for b in y)
r = sxy/sqrt(sxx*syy); r2 = sxy**2/(sxx*syy)
assert round(float(r), 2) == 0.94 and round(float(r2), 2) == 0.89 and round(float(r2)*100) == 89
# example 2
assert D("0.82")**2 == D("0.6724") and round(0.6724*100) == 67 and 100-67 == 33
# example 3
assert sqrt(D("0.49")) == D("0.7")
# exam
assert D("0.87")**2 == D("0.7569") and round(0.7569*100) == 76 and 100-76 == 24
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("STA10 check: all values and anchors OK")
