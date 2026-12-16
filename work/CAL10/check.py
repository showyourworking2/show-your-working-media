"""CAL10: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import symbols, sin, cos, tan, sec, exp, diff, simplify, solveset, Rational as R, S as SS, E, N
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import CAL10 as S
from common_checks import structure
x = symbols("x", real=True)
Z = lambda a, b: simplify(a - b) == 0
# hook / back to hook
y = (2*x + 3)/(x - 1); d = diff(y, x)
assert Z(d, -5/(x - 1)**2) and Z((x - 1)*2 - (2*x + 3), -5) and d.subs(x, 2) == -5
assert y.subs(x, 2) == 7 and round(float(y.subs(x, R(21, 10))), 2) == 6.55
assert -5 < float((y.subs(x, R(21, 10)) - 7)/R(1, 10)) < -4.4 and round(float((y.subs(x, R(21, 10)) - 7)/R(1, 10)), 1) == -4.5
# idea
assert Z(diff(x**2/x, x), 1) and Z(2*x/1, 2*x) and not Z(2*x, 1)
assert Z((x**3 + 4*x)/x**2, x + 4/x)
# example 1
y1 = x**2/(x + 1); d1 = diff(y1, x)
assert Z(d1, ((x + 1)*2*x - x**2)/(x + 1)**2) and Z(d1, x*(x + 2)/(x + 1)**2) and Z((x + 1)*2*x - x**2, x**2 + 2*x)
assert d1.subs(x, 1) == R(3, 4) and (1 + 2)*1 == 3 and 2**2 == 4
# example 2
y2 = exp(x)/x; d2 = diff(y2, x)
assert Z(d2, exp(x)*(x - 1)/x**2) and Z(d2, (x*exp(x) - exp(x))/x**2)
assert solveset(d2, x, SS.Reals) == {1} and y2.subs(x, 1) == E and round(float(E), 2) == 2.72
assert d2.subs(x, R(1, 2)) < 0 < d2.subs(x, 2)
# example 3
y3 = x/(x**2 + 1); d3 = diff(y3, x)
assert Z(d3, (1 - x**2)/(x**2 + 1)**2) and Z((x**2 + 1) - 2*x**2, 1 - x**2)
assert solveset(d3, x, SS.Reals) == {-1, 1} and y3.subs(x, 1) == R(1, 2) and y3.subs(x, -1) == -R(1, 2)
assert d3.subs(x, 0) == 1 and d3.subs(x, 2) < 0 and d3.subs(x, -2) < 0
assert diff(y3, x, 2).subs(x, 1) < 0 < diff(y3, x, 2).subs(x, -1)
# mistakes
assert Z(diff(x/(x + 1), x), 1/(x + 1)**2) and Z((x + 1) - x, 1) and not Z(diff(x/(x + 1), x), 1)
assert not Z(diff(x**2/(x + 1), x), (x**2*1 - (x + 1)*2*x)/(x + 1)**2)
# exam
dt = diff(sin(x)/cos(x), x)
assert Z(dt, 1/cos(x)**2) and Z(dt, sec(x)**2) and Z(cos(x)**2 + sin(x)**2, 1) and Z(diff(cos(x), x), -sin(x))
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
assert S.YT["title"].startswith("The Quotient Rule")
print("CAL10 check: all values and anchors OK")
