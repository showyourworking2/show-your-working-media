"""TRG01: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import pi, Rational as R, sin, sqrt, nsimplify, N, simplify, solve, symbols, deg
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import TRG01 as S
from common_checks import structure
t = symbols("theta", positive=True)
r2 = lambda v, d=2: round(float(v), d)
# hook: degrees misuse vs circumference
assert 6 * 40 == 240 and r2(2 * pi * 6, 1) == 37.7 and round(float(2 * pi * 6)) == 38 and 240 > 2 * pi * 6
# idea: 2π rad = 360°, π = 180°
assert simplify(deg(2 * pi)) == 360 and simplify(deg(pi)) == 180
# converting
assert simplify(60 * pi / 180) == pi / 3 and simplify(R(3, 4) * pi * 180 / pi) == 135 and R(3 * 180, 4) == 135
assert r2(180 / pi, 1) == 57.3 and 180 / pi < 60
# formulas
r = symbols("r", positive=True)
assert simplify(t / (2 * pi) * 2 * pi * r - r * t) == 0 and simplify(t / (2 * pi) * pi * r**2 - r**2 * t / 2) == 0
assert simplify(r**2 * t / 2 - r**2 * sin(t) / 2 - r**2 / 2 * (t - sin(t))) == 0
# example 1
assert R(5) * R(12, 10) == 6 and R(1, 2) * 25 * R(12, 10) == 15 and 5**2 == 25 and R(6, 5) > 1
# example 2 (segment)
seg = R(1, 2) * 10**2 * (pi / 3 - sin(pi / 3))
assert sin(pi / 3) == sqrt(3) / 2 and simplify(seg - 50 * (pi / 3 - sqrt(3) / 2)) == 0
assert simplify(seg - (50 * pi / 3 - 25 * sqrt(3))) == 0
assert r2(50 * pi / 3) == 52.36 and r2(25 * sqrt(3)) == 43.30 and r2(seg) == 9.06 and round(52.36 - 43.30, 2) == 9.06
# back to hook
th = 40 * pi / 180
assert simplify(th - 2 * pi / 9) == 0 and simplify(6 * th - 12 * pi / 9) == 0 and simplify(12 * pi / 9 - 4 * pi / 3) == 0
assert r2(4 * pi / 3) == 4.19 and R(40, 360) == R(1, 9) and simplify(12 * pi / 9 - 4 * pi / 3) == 0
# mistakes: sin(pi/3) evaluated as degrees
from sympy import sin as s_
assert r2(s_(pi / 3 * pi / 180), 3) == 0.018 and r2(sqrt(3) / 2, 3) == 0.866
# exam
sol = solve(R(1, 2) * 4**2 * t - 24, t); assert sol == [3] and R(1, 2) * 16 == 8
assert 4 * 3 == 12 and 12 + 4 + 4 == 20 and 3 < pi and r2(R(1, 2) * pi * 16, 1) == 25.1 and round(float(8 * pi)) == 25
structure(S)
print("TRG01 check: all values and anchors OK")
