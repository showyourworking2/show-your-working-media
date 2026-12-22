"""ALG07: recompute values; check anchors/packaging."""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import ALG07 as S
from common_checks import structure
from sympy import Rational as R
C = lambda n: 600+8*n; Rv = lambda n: 20*n; P = lambda n: Rv(n)-C(n)
assert P(40) == -120 and C(50) == Rv(50) == 1000 and (C(40), Rv(40)) == (920, 800) and (C(60), Rv(60), P(60)) == (1080, 1200, 120)
assert P(100) == 600 and R(600, 12) == 50
assert R(150)/(4-R(3,2)) == 60 and 4*60 == 240 and 400-(150+R(3,2)*100) == 100
structure(S); print("ALG07 check: all values and anchors OK")
