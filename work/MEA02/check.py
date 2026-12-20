"""MEA02: recompute with sympy; check anchors/packaging."""
import sys, os
from sympy import Rational as R, sqrt
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import MEA02 as S
from common_checks import structure
r = lambda x, d: round(float(x), d)
# hook / back to hook
f2 = 80**2 + 60**2; assert 80**2 == 6400 and 60**2 == 3600 and f2 == 10000 and sqrt(f2) == 100 and 105 > 100
d2 = f2 + 45**2; assert 45**2 == 2025 and d2 == 12025 and r(sqrt(d2), 1) == 109.7 and sqrt(d2) > 105
assert d2 == 80**2 + 60**2 + 45**2
# example 1
a, b = R(48, 10), R(14, 10)
assert a**2 == R(2304, 100) and b**2 == R(196, 100) and a**2 + b**2 == 25 and sqrt(a**2 + b**2) == 5
# example 2
c, b = R(52, 10), R(16, 10)
assert c**2 == R(2704, 100) and b**2 == R(256, 100) and c**2 - b**2 == R(2448, 100)
h = sqrt(c**2 - b**2); assert r(h, 2) == 4.95 and h < c
# converse
assert 15**2 == 225 and 9**2 + 12**2 == 225 and 81 + 144 == 225
assert 7**2 + 9**2 == 130 and 12**2 == 144 and 130 != 144
# mistakes
assert r(sqrt(c**2 + b**2), 2) == 5.44 and sqrt(c**2 + b**2) > c and R(48, 10) + R(14, 10) == R(62, 10)
# exam
diag2 = 10**2 + 10**2; assert diag2 == 200 and diag2 / R(4) == 50 and (sqrt(diag2) / 2)**2 == 50
h2 = 13**2 - 50; assert h2 == 119 and r(sqrt(h2), 2) == 10.91
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("MEA02 check: all values and anchors OK")
