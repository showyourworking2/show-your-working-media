"""MEA04: recompute with sympy; check anchors/packaging."""
import sys, os
from sympy import Rational as R, pi, sqrt
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import MEA04 as S
from common_checks import structure
r = lambda x, d=2: round(float(x), d)
# hook / back to hook: closed cylinder r=4, h=10
ends, curved = 2 * pi * 4**2, 2 * pi * 4 * 10
assert ends == 32 * pi and curved == 80 * pi and r(curved) == 251.33
assert ends + curved == 112 * pi and r(112 * pi) == 351.86 and round(float(ends)) == 101  # "about a hundred" missed
# formulas: sphere r=10
assert 4 * pi * 10**2 == 400 * pi and r(400 * pi) == 1256.64
# example 1: 3-4-5 prism, length 10
assert 3**2 + 4**2 == 5**2
e = 2 * R(1, 2) * 3 * 4; s = (3 + 4 + 5) * 10
assert e == 12 and s == 120 and e + s == 132
# example 2: square pyramid base 10, height 12
sl = sqrt(12**2 + 5**2); assert 12**2 + 5**2 == 169 and sl == 13
assert 10 * 10 == 100 and R(1, 2) * 10 * 13 == 65 and 4 * 65 == 260 and 100 + 260 == 360
# example 3: silo r=3, h=8, hemisphere roof, no floor
wall, roof = 2 * pi * 3 * 8, R(1, 2) * 4 * pi * 3**2
assert wall == 48 * pi and roof == 18 * pi and 2 * pi * 9 == roof and r(wall + roof) == 207.35
# mistakes
assert 100 + 4 * R(1, 2) * 10 * 12 == 340
assert wall + roof + pi * 3**2 == 75 * pi and r(75 * pi) == 235.62
# exam: cone no base, d=16, h=15, 20 hats
rr = 8; sh = sqrt(rr**2 + 15**2); assert rr**2 + 15**2 == 289 and sh == 17
one = pi * rr * sh; assert one == 136 * pi and r(one) == 427.26
tw = 20 * one; assert tw == 2720 * pi and r(tw) == 8545.13 and r(tw / 10000) == 0.85
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("MEA04 check: all values and anchors OK")
