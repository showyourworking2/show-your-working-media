"""CAL07: recompute every value shown or spoken; check anchors/packaging."""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import CAL07 as S
from common_checks import structure
from sympy import symbols, diff, expand, factor, solve, integrate, Abs, Piecewise, nsolve
t = symbols("t", real=True)
def dist(x, a, b):
    v = diff(x, t); return integrate(Abs(v), (t, a, b))
# hook / example 2 / back to hook
x = t**3 - 6*t**2 + 9*t
v = diff(x, t); a = diff(v, t)
assert expand(v - (3*t**2 - 12*t + 9)) == 0 and expand(v - 3*(t - 1)*(t - 3)) == 0 and expand(3*(t**2 - 4*t + 3) - v) == 0
assert sorted(solve(v, t)) == [1, 3] and expand(a - (6*t - 12)) == 0
assert x.subs(t, 1) == 4 == 1 - 6 + 9 and x.subs(t, 3) == 0 == 27 - 54 + 27 and x.subs(t, 4) == 4 == 64 - 96 + 36 and x.subs(t, 0) == 0
assert a.subs(t, 1) == -6 and a.subs(t, 3) == 6
assert dist(x, 0, 4) == 12 and dist(x, 0, 1) == 4 and dist(x, 1, 3) == 4 and dist(x, 3, 4) == 4
assert x.subs(t, 4) - x.subs(t, 0) == 4
# signs of v: positive on (0,1), negative on (1,3), positive on (3,4)
assert v.subs(t, 0.5) > 0 and v.subs(t, 2) < 0 and v.subs(t, 3.5) > 0
assert S.V(0) == 9 and S.V(2) == -3 and S.V(4) == 9 and all(S.X(k) == x.subs(t, k) for k in range(5))
# example 1
x1 = t**2 - 4*t + 3; v1 = diff(x1, t)
assert x1.subs(t, 0) == 3 and v1 == 2*t - 4 and v1.subs(t, 0) == -4 and solve(v1, t) == [2]
assert x1.subs(t, 2) == -1 == 4 - 8 + 3 and diff(v1, t) == 2
# mistake 2 statement: slowing when v, a opposite signs (speed derivative = v*a/|v|)
for tv in (0.5, 1.5, 2.5, 3.5):
    sp = Abs(v); assert (diff(sp, t).subs(t, tv) < 0) == (v.subs(t, tv)*a.subs(t, tv) < 0)
# exam
xe = 2*t**3 - 9*t**2 + 12*t - 4; ve = diff(xe, t)
assert expand(ve - (6*t**2 - 18*t + 12)) == 0 and expand(ve - 6*(t - 1)*(t - 2)) == 0 and sorted(solve(ve, t)) == [1, 2]
assert xe.subs(t, 0) == -4 and xe.subs(t, 1) == 1 == 2 - 9 + 12 - 4 and xe.subs(t, 2) == 0 == 16 - 36 + 24 - 4
assert dist(xe, 0, 1) == 5 and dist(xe, 1, 2) == 1 and dist(xe, 0, 2) == 6
structure(S); print("CAL07 check: all values and anchors OK")
