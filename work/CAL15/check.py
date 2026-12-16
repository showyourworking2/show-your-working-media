"""CAL15: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import symbols, exp, sqrt, diff, simplify, solveset, factor, Rational as R, S as SS, limit, oo
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import CAL15 as S
from common_checks import structure
x = symbols("x", real=True)
Z = lambda a, b: simplify(a - b) == 0
# hook
f = x**3 - 3*x**2 + 4
assert Z(f, (x + 1)*(x - 2)**2) and f.subs(x, 0) == 4 and solveset(f, x, SS.Reals) == {-1, 2}
d1 = diff(f, x); d2 = diff(f, x, 2)
assert Z(d1, 3*x*(x - 2)) and solveset(d1, x, SS.Reals) == {0, 2}
assert f.subs(x, 0) == 4 and f.subs(x, 2) == 0 and d2.subs(x, 0) < 0 < d2.subs(x, 2)
assert Z(d2, 6*x - 6) and solveset(d2, x, SS.Reals) == {1} and f.subs(x, 1) == 2
assert limit(f, x, oo) == oo and limit(f, x, -oo) == -oo
# ex 1
g = x**3 - 12*x
assert Z(g, x*(x**2 - 12)) and solveset(g, x, SS.Reals) == {0, 2*sqrt(3), -2*sqrt(3)}
assert round(float(2*sqrt(3)), 2) == 3.46
assert Z(diff(g, x), 3*x**2 - 12) and solveset(diff(g, x), x, SS.Reals) == {-2, 2}
assert Z(diff(g, x, 2), 6*x) and diff(g, x, 2).subs(x, -2) < 0 < diff(g, x, 2).subs(x, 2)
assert g.subs(x, -2) == 16 and g.subs(x, 2) == -16 and solveset(diff(g, x, 2), x, SS.Reals) == {0}
# ex 2
h = x*exp(-x)
assert solveset(h, x, SS.Reals) == {0}
assert Z(diff(h, x), exp(-x)*(1 - x)) and solveset(diff(h, x), x, SS.Reals) == {1}
assert Z(h.subs(x, 1), exp(-1)) and round(float(exp(-1)), 2) == 0.37
assert Z(diff(h, x, 2), exp(-x)*(x - 2)) and solveset(diff(h, x, 2), x, SS.Reals) == {2}
assert Z(h.subs(x, 2), 2*exp(-2)) and round(float(2*exp(-2)), 2) == 0.27
assert diff(h, x).subs(x, 0) > 0 > diff(h, x).subs(x, 2)
assert diff(h, x, 2).subs(x, 1) < 0 < diff(h, x, 2).subs(x, 3)
assert limit(h, x, oo) == 0 and h.subs(x, 5) > 0
# ex 3
F = x**3/3 - x**2 - 3*x; dF = diff(F, x)
assert Z(dF, x**2 - 2*x - 3) and Z(dF, (x + 1)*(x - 3)) and solveset(dF, x, SS.Reals) == {-1, 3}
assert diff(F, x, 2).subs(x, -1) < 0 < diff(F, x, 2).subs(x, 3) and solveset(diff(F, x, 2), x, SS.Reals) == {1}
assert dF.subs(x, 1) == -4 and dF.subs(x, -2) > 0 > dF.subs(x, 0) and dF.subs(x, 4) > 0
# exam
e = x**3 - 6*x**2 + 9*x
assert Z(e, x*(x - 3)**2) and solveset(e, x, SS.Reals) == {0, 3}
assert Z(diff(e, x), 3*(x - 1)*(x - 3)) and solveset(diff(e, x), x, SS.Reals) == {1, 3}
assert e.subs(x, 1) == 4 and e.subs(x, 3) == 0
assert Z(diff(e, x, 2), 6*x - 12) and diff(e, x, 2).subs(x, 1) < 0 < diff(e, x, 2).subs(x, 3)
assert solveset(diff(e, x, 2), x, SS.Reals) == {2} and e.subs(x, 2) == 2
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
assert S.YT["title"].startswith("Curve Sketching")
print("CAL15 check: all values and anchors OK")
