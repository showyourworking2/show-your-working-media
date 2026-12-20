"""MEA05: recompute with sympy; check anchors/packaging."""
import sys, os
from sympy import Rational as R, pi, solve, symbols
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import MEA05 as S
from common_checks import structure
r = lambda x, d=2: round(float(x), d)
# hook / back to hook
V = 60 * 30 * 40; assert V == 72000 and R(V, 1000) == 72
# pyramid line
assert R(1, 3) * 6**2 * 4 == 48
# capacity
assert 10 * 10 * 10 == 1000 and 100**3 == 1000000 and 1000000 / 1000 == 1000
# example 1: cylinder r=1.2, h=2
t = pi * R(12, 10)**2 * 2; assert R(12, 10)**2 == R(144, 100) and t == R(288, 100) * pi
assert r(t) == 9.05 and round(float(t * 1000)) == 9048
# example 2: cone r=3,h=10 + hemisphere r=3
cone = R(1, 3) * pi * 3**2 * 10; hem = R(1, 2) * R(4, 3) * pi * 3**3
assert cone == 30 * pi and hem == 18 * pi and R(2, 3) * 27 == 18
assert cone + hem == 48 * pi and r(48 * pi) == 150.80 and r(48 * pi, 1) == 150.8
# mistakes
assert r(pi * 9 * 10) == 282.74 and r(30 * pi) == 94.25
# exam: hemisphere r=9 into cylinder r=6
b = R(1, 2) * R(4, 3) * pi * 9**3; assert 9**3 == 729 and R(2, 3) * 729 == 486 and b == 486 * pi
assert r(b) == 1526.81 and r(b / 1000) == 1.53
h = symbols("h"); sol = solve(pi * 6**2 * h - b, h); assert sol == [R(27, 2)] and 6**2 == 36
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("MEA05 check: all values and anchors OK")
