"""FIN06: recompute with sympy; check anchors/packaging."""
import sys, os
from sympy import Rational as R
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import FIN06 as S
from common_checks import structure
cents = lambda x: R(round(x*100), 100)
# hook / back to hook
usd = 1000*R(62,100); assert usd == 620
back = usd/R(68,100); assert cents(back) == R(91176,100) and 1000-cents(back) == R(8824,100) and 85 < 1000-back < 90
# example 1
assert 1500*R(61,100) == 915 and 915 < 1500
# example 2
v = R(45000)/R(975,10); assert 461.538 <= float(v) < 461.539 and cents(v) == R(46154,100)
# example 3
assert R(15,1000)*800 == 12 and 800-12 == 788 and 788*R(66,100) == R(52008,100)
# mistakes
assert 240*R(61,100) == R(14640,100) and cents(R(240)/R(61,100)) == R(39344,100)
assert 500*R(68,100) == 340 and 500*R(62,100) == 310
# exam
assert R(2,100)*2400 == 48 and 2400-48 == 2352 and 2352*R(108,100) == R(254016,100)
w = R(350)/R(114,100); assert 307.017 <= float(w) < 307.018 and cents(w) == R(30702,100)
assert R(68,100) > R(62,100) and R(114,100) > R(108,100)   # buy rate gives customer less on the way back
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("FIN06 check: all values and anchors OK")
