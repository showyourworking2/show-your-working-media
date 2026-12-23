"""TRI06: recompute every value shown or spoken; check anchors/packaging."""
import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import TRI06 as S
from common_checks import structure
from sympy import cos, sin, acos, asin, pi, N, sqrt, Rational as R
d = lambda a: a*pi/180
cd = lambda a: float(N(cos(d(a)), 15)); sd = lambda a: float(N(sin(d(a)), 15))
deg = lambda e: float(N(e*180/pi, 15))
r = round
# hook / back to the boats
d2 = 8**2 + 11**2 - 2*8*11*cd(40)
assert 8**2 + 11**2 == 185 and 2*8*11 == 176 and r(d2, 2) == 50.18 and r(math.sqrt(d2), 2) == 7.08
# example 1
assert cos(d(120)) == -R(1, 2) and -70*(-R(1, 2)) == 35 and 2*5*7 == 70
assert 25 + 49 + 35 == 109 and 5**2 + 7**2 - 2*5*7*cos(d(120)) == 109 and r(float(N(sqrt(109))), 2) == 10.44
assert sqrt(109) > 7
# example 2
cth = R(6**2 + 8**2 - 11**2, 2*6*8); assert cth == R(-21, 96) and 36 + 64 - 121 == -21 and 2*6*8 == 96
assert r(deg(acos(cth)), 1) == 102.6
# example 3
assert 9**2 == 81 and 12**2 == 144 and 2*9*12 == 216
c2 = 81 + 144 - 216*cd(50); c = math.sqrt(c2)
assert r(c2, 2) == 86.16 and r(c, 2) == 9.28
sA = 9*sd(50)/c; assert r(sA, 4) == 0.7428 and r(math.degrees(math.asin(sA)), 1) == 48.0
assert 9 < c < 12   # 9 is the shortest side
# exam
cX = R(9**2 + 8**2 - 14**2, 2*9*8); assert cX == R(-51, 144) and 81 + 64 - 196 == -51 and 2*9*8 == 144
X = deg(acos(cX)); assert r(X, 1) == 110.7
cY = R(14**2 + 8**2 - 9**2, 2*14*8); assert cY == R(179, 224) and 196 + 64 - 81 == 179 and 2*14*8 == 224
Y = deg(acos(cY)); assert r(Y, 1) == 37.0
assert r(180 - X - Y, 1) == 32.3
# sanity: cosine rule reduces to Pythagoras at 90
assert cos(d(90)) == 0
structure(S); print("TRI06 check: all values and anchors OK")
