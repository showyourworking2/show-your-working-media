"""CAL14: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import symbols, exp, sqrt, diff, simplify, solveset, factor, Rational as R, S as SS, N
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import CAL14 as S
from common_checks import structure
x, t = symbols("x t", real=True)
Z = lambda a, b: simplify(a - b) == 0
# hook / back to hook
y = x**4; d2 = diff(y, x, 2)
assert Z(d2, 12*x**2) and solveset(d2, x, SS.Reals) == {0} and d2.subs(x, -1) == 12 and d2.subs(x, 1) == 12
assert diff(y, x).subs(x, -1) < 0 < diff(y, x).subs(x, 1) and y.subs(x, 0) == 0
# idea: x^3 - 3x^2
yc = x**3 - 3*x**2
assert Z(diff(yc, x, 2), 6*x - 6) and solveset(diff(yc, x, 2), x, SS.Reals) == {1}
# example 1
y1 = x**3 - 6*x**2 + 9*x + 1; d1 = diff(y1, x); dd1 = diff(y1, x, 2)
assert Z(d1, 3*x**2 - 12*x + 9) and Z(d1, 3*(x - 1)*(x - 3)) and solveset(d1, x, SS.Reals) == {1, 3}
assert Z(dd1, 6*x - 12) and dd1.subs(x, 1) == -6 and dd1.subs(x, 3) == 6
assert y1.subs(x, 1) == 5 and y1.subs(x, 3) == 1 and solveset(dd1, x, SS.Reals) == {2} and y1.subs(x, 2) == 3
assert dd1.subs(x, 1) < 0 < dd1.subs(x, 3)
# example 2
y2 = x**4 - 4*x**3; dd2 = diff(y2, x, 2)
assert Z(diff(y2, x), 4*x**3 - 12*x**2) and Z(dd2, 12*x**2 - 24*x) and Z(dd2, 12*x*(x - 2))
assert solveset(dd2, x, SS.Reals) == {0, 2}
assert dd2.subs(x, -1) > 0 and dd2.subs(x, 1) < 0 and dd2.subs(x, 3) > 0
assert y2.subs(x, 0) == 0 and y2.subs(x, 2) == -16 and 16 - 32 == -16
# example 3
p = t**3 - 6*t**2 + 9*t; v = diff(p, t); a = diff(p, t, 2)
assert Z(v, 3*t**2 - 12*t + 9) and Z(v, 3*(t - 1)*(t - 3)) and solveset(v, t, SS.Reals) == {1, 3}
assert Z(a, 6*t - 12) and a.subs(t, 1) == -6 and a.subs(t, 3) == 6
assert p.subs(t, 1) == 4 and p.subs(t, 3) == 0
# mistakes: min/max rule
assert diff(x**2, x, 2) > 0 and diff(-x**2, x, 2) < 0
# exam
ye = exp(-x**2); de = diff(ye, x); dde = diff(ye, x, 2)
assert Z(de, -2*x*exp(-x**2))
assert Z(dde, -2*exp(-x**2) + 4*x**2*exp(-x**2)) and Z(dde, (4*x**2 - 2)*exp(-x**2)) and Z(dde, 2*(2*x**2 - 1)*exp(-x**2))
assert Z(-2*exp(-x**2) + (-2*x)*(-2*x)*exp(-x**2), dde)
sols = solveset(dde, x, SS.Reals); assert sols == {-1/sqrt(2), 1/sqrt(2)}, sols
assert Z(ye.subs(x, 1/sqrt(2)), exp(R(-1, 2))) and round(float(exp(R(-1, 2))), 2) == 0.61
assert dde.subs(x, 0) < 0 < dde.subs(x, 1) and dde.subs(x, 0) < 0 < dde.subs(x, -1)
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
assert S.YT["title"].startswith("Second Derivative")
print("CAL14 check: all values and anchors OK")
