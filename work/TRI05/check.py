"""TRI05: recompute every value shown or spoken; check anchors/packaging."""
import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import TRI05 as S
from common_checks import structure
from sympy import sin, asin, pi, N, Rational as R
d = lambda a: a*pi/180
sd = lambda a: float(N(sin(d(a))))
deg = lambda s: math.degrees(math.asin(s))
r = lambda v, n=1: round(v, n)
assert r(12*sd(30)/8, 4) == 0.75 and r(12*sd(30), 4) == 6
b1 = deg(0.75); b2 = 180-b1; assert r(b1) == 48.6 and r(b2) == 131.4
assert r(150-b1) == 101.4 and r(150-b2) == 18.6 and r(30+b1) == 78.6 and r(30+b2) == 161.4
assert r(16*sd(150-b1)) == 15.7 and r(16*sd(150-b2)) == 5.1
s = 11*sd(40)/9; assert r(s, 4) == 0.7856
B1 = deg(s); B2 = 180-B1; assert r(B1) == 51.8 and r(B2) == 128.2
C1, C2 = 140-B1, 140-B2; assert r(C1) == 88.2 and r(C2) == 11.8
assert r(9*sd(C1)/sd(40)) == 14.0 and r(9*sd(C2)/sd(40)) == 2.9
structure(S); print("TRI05 check: all values and anchors OK")
