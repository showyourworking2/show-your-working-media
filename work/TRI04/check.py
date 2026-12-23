"""TRI04: recompute every value shown or spoken; check anchors/packaging."""
import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import TRI04 as S
from common_checks import structure
from sympy import sin, asin, pi, N, Rational as R
d = lambda a: a*pi/180
sd = lambda a: float(N(sin(d(a))))
deg = lambda s: math.degrees(math.asin(s))
r = lambda v, n=1: round(v, n)
x = 500*sd(60)/sd(70); assert r(x, 0) == 461 and 180-50-60 == 70
sb = 7*sd(65)/10; assert r(sb, 4) == 0.6344 and r(deg(sb)) == 39.4
q_ = 12*sd(80)/sd(35); assert 180-35-80 == 65 and r(q_) == 20.6 and r(0.5*12*q_*sd(65), 0) == 112
structure(S); print("TRI04 check: all values and anchors OK")
