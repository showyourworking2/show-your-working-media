"""CAL09: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import symbols, sin, cos, exp, log, sqrt, diff, simplify, solveset, Rational as R, S as SS, pi, E, N, factor
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import CAL09 as S
from common_checks import structure
x = symbols("x", positive=True)
Z = lambda a, b: simplify(a - b) == 0
# hook / back to hook
y = x**2*sin(x); d = diff(y, x)
assert Z(d, 2*x*sin(x) + x**2*cos(x)) and not Z(d, 2*x*cos(x))
assert (2*x*cos(x)).subs(x, pi/2) == 0 and d.subs(x, pi/2) == pi and round(float(pi), 2) == 3.14
assert round(float(y.subs(x, R(3, 2))), 2) == 2.24 and round(float(y.subs(x, R(8, 5))), 2) == 2.56
slope = (y.subs(x, R(8, 5)) - y.subs(x, R(3, 2)))/R(1, 10); assert 3.0 < float(slope) < 3.3
# idea
assert Z(diff(x*x, x), 2*x) and 1*1 == 1
u, v = symbols("u v")
# example 1
y1 = x**3*exp(2*x); d1 = diff(y1, x)
assert Z(d1, 3*x**2*exp(2*x) + 2*x**3*exp(2*x)) and Z(d1, x**2*exp(2*x)*(3 + 2*x))
assert Z(d1.subs(x, 1), 5*exp(2)) and round(float(d1.subs(x, 1)), 2) == 36.95
# example 2
y2 = x*log(x); d2 = diff(y2, x)
assert Z(d2, log(x) + 1) and solveset(d2, x, SS.Reals) == {exp(-1)}
assert round(float(exp(-1)), 2) == 0.37 and Z(y2.subs(x, exp(-1)), -exp(-1)) and round(float(-exp(-1)), 2) == -0.37
assert diff(y2, x, 2).subs(x, exp(-1)) > 0
# example 3
y3 = x**2*(2*x + 1)**3; d3 = diff(y3, x)
assert Z(d3, 2*x*(2*x + 1)**3 + 6*x**2*(2*x + 1)**2) and Z(d3, 2*x*(2*x + 1)**2*(5*x + 1))
assert Z((2*x + 1) + 3*x, 5*x + 1) and d3.subs(x, 1) == 108 and 2*9*6 == 108
# mistakes
assert Z(diff(x*exp(x), x), (1 + x)*exp(x)) and not Z(diff(x*exp(x), x), exp(x))
assert Z(diff(x*sin(2*x), x), sin(2*x) + 2*x*cos(2*x)) and not Z(diff(x*sin(2*x), x), sin(2*x) + x*cos(2*x))
# exam
ye = x*exp(-x); de = diff(ye, x)
assert Z(de, exp(-x)*(1 - x)) and solveset(de, x, SS.Reals) == {1}
assert Z(ye.subs(x, 1), exp(-1)) and round(float(exp(-1)), 2) == 0.37
assert de.subs(x, 0) == 1 and de.subs(x, 2) == -exp(-2)
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
assert S.YT["title"].startswith("The Product Rule")
print("CAL09 check: all values and anchors OK")
