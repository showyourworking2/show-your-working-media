"""ALG10: recompute every value shown or spoken; check anchors/packaging."""
import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import ALG10 as S
from common_checks import structure
from sympy import Rational as R, tan, pi, atan, N
assert 24/8 == 3 and 4*6 == 24 and 24/12 == 2 and 10/5 == 2 and 2*35 == 70
assert [2*18, 3*12, 6*6] == [36]*3
k = 15*4; assert k == 60 and R(k,10) == 6 and R(k)/R(5,2) == 24
structure(S); print("ALG10 check: all values and anchors OK")
