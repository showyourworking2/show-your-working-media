"""ALG03: recompute with sympy; check anchors/packaging."""
import sys, os
from sympy import *
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
D = lambda s: Rational(str(s))
import ALG03 as S
x, y = symbols("x y")
def line(p, q):
    m = Rational(q[1] - p[1], q[0] - p[0]); return m, m * x + p[1] - m * p[0]
def solved(eq): return expand(solve(eq, y)[0])
# hook / back to hook
h = solved(Eq(2*x + 3*y, 12)); assert h == -Rational(2, 3)*x + 4 and h.subs(x, 6) == 0
# idea: y = 2x + 1
assert (2*x + 1).subs(x, 0) == 1 and (2*x + 1).subs(x, 1) == 3
# ex 1
m, e = line((-2, 7), (4, -5)); assert -5 - 7 == -12 and 4 - (-2) == 6 and m == -2 and e == -2*x + 3
# ex 2
m, e = line((0, -1), (3, 1)); assert m == Rational(2, 3) and e == Rational(2, 3)*x - 1 and e.subs(x, 3) == 1
# ex 3
e = solved(Eq(3*x - 4*y, 24)); assert e == Rational(3, 4)*x - 6 and e.subs(x, 0) == -6 and solve(e, x) == [8]
# mistakes
m, _ = line((1, 2), (3, 8)); assert m == 3 and Rational(3 - 1, 8 - 2) == Rational(1, 3)
assert solve(2*x - 6, x) == [3] and (2*x - 6).subs(x, 0) == -6
# exam
m, e = line((0, 6), (4, -2)); assert -2 - 6 == -8 and m == -2 and e == -2*x + 6 and solve(e, x) == [3] and e.subs(x, 10) == -14
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("ALG03 check: all values and anchors OK")
