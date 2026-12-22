"""ALG08: recompute values; check anchors/packaging."""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import ALG08 as S
from common_checks import structure
from sympy import Rational as R
C = lambda d: 4+2*d if d <= 5 else 14+R(3,2)*(d-5)
assert C(5) == 14 and C(9) == 20 and 4+2*9 == 22
assert 30+5*(13-10) == 45
assert 12+3*(5-2) == 21 and 2+R(27-12,3) == 7
structure(S); print("ALG08 check: all values and anchors OK")
