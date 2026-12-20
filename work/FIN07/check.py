"""FIN07: recompute with sympy; check anchors/packaging."""
import sys, os
from sympy import Rational as R
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import FIN07 as S
from common_checks import structure
yld = lambda d, p: R(d)/R(p)*100
# hook
assert yld(2, 50) == 4 and yld(R(90,100), 15) == 6
# example 1
assert 1200*R(34,100) == 408 and yld(R(34,100), R(850,100)) == 4
# example 2
eps = R(42_000_000, 50_000_000); assert eps == R(84,100) and R(1260,100)/eps == 15
# example 3
buy = 500*R(640,100); assert buy == 3200 and buy*R(1,100) == 32 and buy*R(101,100) == 3232
sell = 500*R(710,100); assert sell == 3550 and sell*R(1,100) == R(3550,100) and sell*R(99,100) == R(351450,100)
assert sell*R(99,100) - 3232 == R(28250,100)
# mistakes
assert R(34)/R(850,100)*100 == 400 and (R(710,100)-R(640,100))*500 == 350
# exam
eps = R(18,24); assert eps == R(75,100) and 9/eps == 12 and 2000*R(45,100) == 900 and yld(R(45,100), 9) == 5
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("FIN07 check: all values and anchors OK")
