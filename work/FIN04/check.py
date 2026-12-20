"""FIN04: recompute with sympy; check anchors/packaging."""
import sys, os
from sympy import Rational as R, N
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import FIN04 as S
from common_checks import structure
assert 100*R(12,10)*R(8,10) == 96
assert 150*R(8,10)*R(9,10) == 108 and 150*R(7,10) == 105
assert R(132)/R(11,10) == 120 and 132-120 == 12
assert 104-80 == 24 and R(24,80) == R(3,10)
assert 640*R(145,100) == 928 and 928*R(9,10) == R(83520,100) and R(83520,100)-640 == R(19520,100)
assert R(19520,100)/640*100 == R(305,10)
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("FIN04 check: all values and anchors OK")
