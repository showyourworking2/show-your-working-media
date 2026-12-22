"""CAL18: recompute every value shown or spoken; check anchors/packaging."""
import sys, os
from sympy import symbols, Rational as R, diff, nsolve, solve, sqrt, Float, Eq, expand, factor
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import CAL18 as S
from common_checks import structure
x, y, x0 = symbols("x y x0")
r = lambda v, d: round(float(v), d)

f = x**3 + x - 3; df = diff(f, x)
root = nsolve(f, x, 1.2)
assert r(root, 5) == 1.21341
assert all(f.subs(x, t) != 0 for t in (1, -1, 3, -3))           # no rational roots
assert f.subs(x, 1) == -1 and f.subs(x, 2) == 7
# bisection
assert f.subs(x, R(3, 2)) == R(15, 8) and r(R(15, 8), 2) == 1.88
assert f.subs(x, R(5, 4)) == R(13, 64) and r(R(13, 64), 2) == 0.20
assert r(f.subs(x, R(9, 8)), 2) == -0.45 and f.subs(x, R(9, 8)) < 0
assert R(5, 4) - R(9, 8) == R(1, 8) and R(9, 8) < root < R(5, 4)
# Newton derivation
F = symbols("F"); D = symbols("D", nonzero=True)
assert solve(Eq(0 - F, D*(x - x0)), x) == [x0 - F/D]
assert expand(f.subs(x, 1) + df.subs(x, 1)*(x - 1)) == 4*x - 5 and solve(4*x - 5) == [R(5, 4)]
# Newton on hook
assert df == 3*x**2 + 1
n = lambda g, a: a - g.subs(x, a)/diff(g, x).subs(x, a)
x1 = n(f, R(1)); x2 = n(f, x1); x3 = n(f, x2)
assert x1 == R(5, 4) and df.subs(x, R(5, 4)) == R(91, 16) and float(R(91, 16)) == 5.6875 and float(R(13, 64)) == 0.203125
assert r(x2, 4) == 1.2143 and r(x3, 5) == 1.21341
assert abs(x3 - root) < 5e-6
x4 = n(f, x3); assert r(x4, 5) == 1.21341
assert r(x2, 6) == 1.214286 and r(f.subs(x, x2), 6) == 0.004738 and r(df.subs(x, x2), 5) == 5.42347 and r(f.subs(x, x2), 4) == 0.0047 and r(df.subs(x, x2), 2) == 5.42
assert r(R(9,4) - R(1,16)/R(9,2), 5) == 2.23611
# failure
h = x**3 - 2*x + 2
assert h.subs(x, 0) == 2 and diff(h, x).subs(x, 0) == -2 and n(h, R(0)) == 1
assert h.subs(x, 1) == 1 and diff(h, x).subs(x, 1) == 1 and n(h, R(1)) == 0
assert r(nsolve(h, x, -1.7), 2) == -1.77 and r(nsolve(h, x, -1.7), 3) == -1.769
# mistakes
assert 1 + R(-1, 4) == R(3, 4) and 1 - R(-1, 4) == R(5, 4)
assert r(n(f, Float("1.21", 30)), 5) == 1.21342
# exam
g = x**2 - 5
e1 = n(g, R(2)); e2 = n(g, e1)
assert g.subs(x, 2) == -1 and diff(g, x).subs(x, 2) == 4 and e1 == R(9, 4)
assert g.subs(x, R(9, 4)) == R(1, 16) and float(R(1, 16)) == 0.0625 and diff(g, x).subs(x, R(9, 4)) == R(9, 2)
assert r(R(1, 16)/R(9, 2), 4) == 0.0139 and r(e2, 4) == 2.2361 and r(sqrt(5), 4) == 2.2361
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("CAL18 check: all values and anchors OK")
