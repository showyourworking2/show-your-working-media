"""MEA03: recompute with sympy; check anchors/packaging."""
import sys, os
from sympy import Rational as R, pi
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import MEA03 as S
from common_checks import structure
r = lambda x, d=2: round(float(x), d)
# hook / back to hook
big, two = pi * 15**2, 2 * pi * 10**2
assert big == 225 * pi and two == 200 * pi and r(big) == 706.86 and r(two) == 628.32 and round(float(big - two)) == 79
# example 1
f = R(120, 360); assert f == R(1, 3)
A = f * pi * 9**2; assert A == 27 * pi and r(A) == 84.82
arc = f * 2 * pi * 9; assert arc == 6 * pi and r(arc) == 18.85
assert r(arc + 18) == 36.85 and r(R(1885, 100) + 9 + 9) == 36.85
# example 2
ann = pi * 10**2 - pi * 6**2; assert ann == 64 * pi and r(ann) == 201.06
# example 3
assert 12 * 8 == 96 and R(1, 2) * pi * 4**2 == 8 * pi and r(8 * pi) == 25.13 and r(96 + 8 * pi) == 121.13
P = 12 + 8 + 12 + R(1, 2) * 2 * pi * 4; assert P == 32 + 4 * pi and r(P) == 44.57
# mistakes
assert round(float(pi * 30**2)) == 2827 and pi * 30**2 / (pi * 15**2) == 4
# exam
T = R(1, 2) * (9 + 5) * 4; assert T == 28
pond = pi * R(12, 10)**2; assert pond == R(144, 100) * pi and r(pond) == 4.52
assert r(T - pond) == 23.48 and r(2 * pi * R(12, 10)) == 7.54
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("MEA03 check: all values and anchors OK")
