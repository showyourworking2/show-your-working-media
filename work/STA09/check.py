"""STA09: check the plotted data support every description (r values), anchors, packaging."""
import sys, os
from sympy import *
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
D = lambda s: Rational(str(s))
import STA09 as S
def r(P):
    X, Y = [D(p[0]) for p in P], [D(p[1]) for p in P]; n = len(P); mx, my = sum(X)/n, sum(Y)/n
    return float(sum((a-mx)*(b-my) for a, b in zip(X, Y)) / sqrt(sum((a-mx)**2 for a in X) * sum((b-my)**2 for b in Y)))
def pred(P, x0):
    X, Y = [D(p[0]) for p in P], [D(p[1]) for p in P]; n = len(P); mx, my = sum(X)/n, sum(Y)/n
    b = sum((a-mx)*(q-my) for a, q in zip(X, Y)) / sum((a-mx)**2 for a in X); return float(my + b*(D(x0)-mx))
for k in ("STUDY", "POS", "NEG", "NONE", "STRONG", "WEAK", "CURVE", "CHOC", "CARS", "CAFE"): print(k, round(r(getattr(S, k)), 3))
assert r(S.STUDY) > .95 and r(S.POS) > .9 and r(S.NEG) < -.9 and abs(r(S.NONE)) < .15 and r(S.STRONG) > .95 and .25 < r(S.WEAK) < .5
assert r(S.CHOC) < -.95 and r(S.CARS) < -.95 and r(S.CAFE) < -.95
print("car pattern at 9:", pred(S.CARS, 9), " cafe pattern at 4:", pred(S.CAFE, 4))
assert 9.5 < pred(S.CARS, 9) < 10.5 and S.CAR_OUT == (9, 28) and len(S.CARS) + 1 == 9
assert pred(S.CAFE, 4) < 150 and S.CAFE_OUT == (4, 270) and len(S.CAFE) + 1 == 8
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("STA09 check: all values and anchors OK")
