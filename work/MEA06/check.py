"""MEA06: recompute with sympy; check anchors/packaging."""
import sys, os
from sympy import Rational as R, sqrt, symbols, solve, Eq
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import MEA06 as S
from common_checks import structure
r = lambda x, d=2: round(float(x), d)
# hook / back to hook
assert 2**3 == 8 and 250 * 8 == 2000 and R(2000, 1000) == 2
# example 1: shadows
h = symbols("h"); k = R(16) / R(24, 10)
assert r(k) == 6.67 and solve(Eq(h / R(18, 10), k), h) == [12]
# cube rule
assert 2**2 == 4 and 2**3 == 8
# example 2: areas 20 and 45
k2 = R(45, 20); assert k2 == R(225, 100) and sqrt(k2) == R(3, 2) and 6 * R(3, 2) == 9
# mistakes
assert 10 * 15 == 150 and 150 * 3 == 450 and 150 * 3**2 == 1350 and 30 * 45 == 1350
assert r(16 * R(24, 10) / R(18, 10)) == 21.33 and 16 * R(18, 10) / R(24, 10) == 12
# exam: SA 54 and 150, V 81
k2 = R(150, 54); assert k2 == R(25, 9); k = sqrt(k2); assert k == R(5, 3) and k**3 == R(125, 27)
assert R(81, 27) == 3 and 81 * k**3 == 375
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("MEA06 check: all values and anchors OK")
