"""TRI03: recompute every value shown or spoken; check anchors/packaging."""
import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import TRI03 as S
from common_checks import structure
from sympy import sin, cos, asin, pi, N, sqrt, Rational as R, nsimplify
d = lambda a: a*pi/180
sd = lambda a: float(N(sin(d(a)), 15)); cd = lambda a: float(N(cos(d(a)), 15))
r = round
heron = lambda a, b, c: (lambda s: sqrt(s*(s-a)*(s-b)*(s-c)))(R(a+b+c, 2))
# hook / back to the block
assert 13+14+15 == 42 and R(42, 2) == 21 and (21-13, 21-14, 21-15) == (8, 7, 6)
assert 21*8*7*6 == 7056 and sqrt(7056) == 84 and heron(13, 14, 15) == 84
# example 1
assert R(1, 2)*8*11 == 44 and r(44*sd(35), 2) == 25.24
# example 2
assert R(1, 2)*5*12 == 30 and R(20, 30) == R(2, 3)
C1 = math.degrees(math.asin(2/3)); assert r(C1, 1) == 41.8 and r(180 - C1, 1) == 138.2
for C in (C1, 180 - C1): assert abs(0.5*5*12*math.sin(math.radians(C)) - 20) < 1e-9
# example 3
assert 5+6+9 == 20 and (10-5, 10-6, 10-9) == (5, 4, 1) and 10*5*4*1 == 200
assert heron(5, 6, 9) == sqrt(200) and r(math.sqrt(200), 2) == 14.14
# exam
assert R(1, 2)*9*12 == 54
A = 54*sd(48); assert r(A, 2) == 40.13
h = 2*A/12; assert r(h, 2) == 6.69 and abs(h - 9*sd(48)) < 1e-12 and r(9*sd(48), 2) == 6.69
# cross-check ½ab sin C against Heron for the exam triangle
PR = math.sqrt(81 + 144 - 216*cd(48)); s = (9 + 12 + PR)/2
assert abs(math.sqrt(s*(s-9)*(s-12)*(s-PR)) - A) < 1e-9
structure(S); print("TRI03 check: all values and anchors OK")
