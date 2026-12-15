"""TRG04: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import pi, Rational as R, sin, cos, tan, sqrt, simplify, symbols, solveset, Interval, S as SS, FiniteSet, factor
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import TRG04 as S
from common_checks import structure
x = symbols("x", real=True)
D = Interval(0, 2 * pi)
sol = lambda eq: solveset(eq, x, D)
# idea: sin x = 1/2
assert sin(pi / 6) == R(1, 2) and sol(sin(x) - R(1, 2)) == FiniteSet(pi / 6, 5 * pi / 6) and pi - pi / 6 == 5 * pi / 6
# example 1
assert cos(pi / 6) == sqrt(3) / 2
assert sol(2 * cos(x) + sqrt(3)) == FiniteSet(5 * pi / 6, 7 * pi / 6) and pi + pi / 6 == 7 * pi / 6
# example 2
assert tan(pi / 3) == sqrt(3) and pi + pi / 3 == 4 * pi / 3
assert sol(sin(x) - sqrt(3) * cos(x)) == FiniteSet(pi / 3, 4 * pi / 3)
assert sol(cos(x)) == FiniteSet(pi / 2, 3 * pi / 2) and all(abs(sin(v)) == 1 for v in (pi / 2, 3 * pi / 2))
# hook
hk = sol(2 * sin(2 * x) - 1)
assert hk == FiniteSet(pi / 12, 5 * pi / 12, 13 * pi / 12, 17 * pi / 12), hk
for a in (pi / 6, 5 * pi / 6, 13 * pi / 6, 17 * pi / 6): assert sin(a) == R(1, 2) and 0 <= a <= 4 * pi
assert pi / 6 + 2 * pi == 13 * pi / 6 and 5 * pi / 6 + 2 * pi == 17 * pi / 6 and 29 * pi / 6 > 4 * pi
# mistakes
assert sol(sin(x) * cos(x) - cos(x)) == FiniteSet(pi / 2, 3 * pi / 2)
assert simplify(factor(sin(x) * cos(x) - cos(x)) - cos(x) * (sin(x) - 1)) == 0
# exam
ex = sol(2 * sin(x + pi / 3) - sqrt(3))
assert ex == FiniteSet(0, pi / 3, 2 * pi), ex
assert sin(pi / 3) == sqrt(3) / 2 and pi / 3 + 2 * pi == 7 * pi / 3 and 2 * pi / 3 + 2 * pi == 8 * pi / 3 > 7 * pi / 3
for a, v in ((pi / 3, 0), (2 * pi / 3, pi / 3), (7 * pi / 3, 2 * pi)): assert a - pi / 3 == v and sin(a) == sqrt(3) / 2
structure(S)
print("TRG04 check: all values and anchors OK")
