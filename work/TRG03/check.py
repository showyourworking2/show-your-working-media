"""TRG03: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import pi, Rational as R, sin, cos, tan, sqrt, simplify, symbols, solveset, Interval, periodicity, maximum, minimum, oo, limit, FiniteSet
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import TRG03 as S
from common_checks import structure
x, a, b, k = symbols("x a b k", real=True)
D = Interval(0, 2 * pi)
eq = lambda u, v: simplify(u - v) == 0
# basic graphs
assert [sin(t) for t in (0, pi / 2, pi, 3 * pi / 2, 2 * pi)] == [0, 1, 0, -1, 0]
assert [cos(t) for t in (0, pi / 2, pi, 3 * pi / 2, 2 * pi)] == [1, 0, -1, 0, 1]
assert periodicity(sin(x), x) == 2 * pi and periodicity(cos(x), x) == 2 * pi and periodicity(tan(x), x) == pi
assert cos(pi / 2) == 0 and cos(3 * pi / 2) == 0 and limit(tan(x), x, pi / 2, "-") == oo
# general rule: period 2π/b; a sin b(x-h) + k ranges k±|a|; shift right h
assert periodicity(sin(3 * (x - 1)), x) == 2 * pi / 3 and periodicity(tan(3 * x), x) == pi / 3
assert eq((2 * sin(3 * (x - R(1, 2))) + 5).subs(x, R(1, 2)), 5)
# example 1
f1 = 2 * cos(x) - 1
assert periodicity(f1, x) == 2 * pi and maximum(f1, x, D) == 1 and minimum(f1, x, D) == -3
assert f1.subs(x, 0) == 1 and f1.subs(x, pi) == -3 and f1.subs(x, 2 * pi) == 1
assert solveset(f1, x, D) == FiniteSet(pi / 3, 5 * pi / 3)
# example 2
f2 = tan(2 * x)
assert periodicity(f2, x) == pi / 2 and cos(2 * pi / 4) == 0 and cos(2 * 3 * pi / 4) == 0 and eq(pi / 4 + pi / 2, 3 * pi / 4)
assert solveset(sin(2 * x), x, Interval(0, pi)) == FiniteSet(0, pi / 2, pi)
assert limit(f2, x, pi / 4, "+") == -oo and limit(f2, x, 3 * pi / 4, "-") == oo
assert [t for t in (pi / 4, 3 * pi / 4) if t <= pi] == [pi / 4, 3 * pi / 4] and not cos(2 * pi / 2) == 0
# example 3
f3 = 2 * sin(x - pi / 3)
assert f3.subs(x, pi / 3) == 0 and f3.subs(x, 5 * pi / 6) == 2 and f3.subs(x, 4 * pi / 3) == 0 and f3.subs(x, 11 * pi / 6) == -2
assert eq(pi / 3 + pi / 2, 5 * pi / 6) and eq(5 * pi / 6 + pi / 2, 4 * pi / 3) and eq(4 * pi / 3 + pi / 2, 11 * pi / 6)
assert maximum(f3, x, D) == 2 and minimum(f3, x, D) == -2
assert f3.subs(x, 0) == -sqrt(3) and eq(f3.subs(x, 2 * pi), -sqrt(3)) and round(float(-sqrt(3)), 2) == -1.73
# back to hook
f4 = 3 * sin(2 * x) + 1
assert periodicity(f4, x) == pi and maximum(f4, x, D) == 4 and minimum(f4, x, D) == -2
assert [f4.subs(x, t) for t in (0, pi / 4, pi / 2, 3 * pi / 4, pi, 2 * pi)] == [1, 4, 1, -2, 1, 1]
assert (2 * pi) / pi == 2
# mistakes
assert periodicity(sin(2 * x), x) == pi and eq(2 * x - pi / 2, 2 * (x - pi / 4))
# exam
y = a * cos(b * x) + k
A, K = R(5 - (-1), 2), R(5 + (-1), 2); assert (A, K) == (3, 2)
per = 2 * (pi / 3); assert per == 2 * pi / 3
B = simplify(2 * pi / per); assert B == 3
ans = y.subs({a: A, b: B, k: K})
assert ans.subs(x, 0) == 5 and ans.subs(x, pi / 3) == -1 and ans.subs(x, 2 * pi / 3) == 5
assert maximum(ans, x, Interval(0, pi / 3)) == 5 and minimum(ans, x, Interval(0, pi / 3)) == -1
assert all(ans.subs(x, t) > -1 for t in (pi / 6, pi / 12, pi / 4))  # no earlier minimum in (0, π/3)
structure(S)
print("TRG03 check: all values and anchors OK")
