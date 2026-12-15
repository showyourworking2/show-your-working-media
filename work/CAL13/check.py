"""CAL13: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import symbols, sin, cos, tan, sec, diff, simplify, pi, sqrt, Rational as R, solveset, Interval, Function, N
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import CAL13 as S
from common_checks import structure
x, t, k = symbols("x t k", real=True)
Z = lambda a, b: simplify(a - b) == 0
# hook / back to hook
d0 = diff(cos(2*x), x)
assert Z(d0, -2*sin(2*x)) and not Z(d0, sin(2*x))
assert sin(2*pi/4) == 1 and d0.subs(x, pi/4) == -2 and cos(2*pi/4) == 0
# idea
assert Z(diff(sin(x), x), cos(x))
g = diff(sin(x), x)
assert [g.subs(x, v) for v in (0, pi/2, pi, 3*pi/2)] == [1, 0, -1, 0]
assert sin(pi/2) == 1 and sin(3*pi/2) == -1
xd = symbols("xd")   # degrees: sin(pi*xd/180) has gradient pi/180 at 0, not 1
assert diff(sin(pi*xd/180), xd).subs(xd, 0) == pi/180
# rules
assert Z(diff(cos(x), x), -sin(x)) and diff(cos(x), x).subs(x, R(1, 10)) < 0
assert Z(diff(tan(x), x), sec(x)**2) and Z(sec(x)**2, 1/cos(x)**2)
assert Z(diff(sin(k*x), x), k*cos(k*x)) and Z(diff(cos(k*x), x), -k*sin(k*x)) and Z(diff(tan(k*x), x), k*sec(k*x)**2)
f = Function("f")
assert Z(diff(sin(f(x)), x), diff(f(x), x)*cos(f(x)))
# example 1
y1 = 3*sin(2*x) - cos(4*x)
d1 = diff(y1, x)
assert Z(d1, 6*cos(2*x) + 4*sin(4*x))
assert cos(pi/3) == R(1, 2) and sin(2*pi/3) == sqrt(3)/2
v1 = d1.subs(x, pi/6)
assert Z(v1, 3 + 2*sqrt(3)) and round(float(v1), 2) == 6.46
# example 2
y2 = tan(2*x)
assert y2.subs(x, pi/8) == 1
d2 = diff(y2, x)
assert Z(d2, 2*sec(2*x)**2) and cos(pi/4) == 1/sqrt(2) and cos(pi/4)**2 == R(1, 2)
m = simplify(d2.subs(x, pi/8)); assert m == 4
assert Z(1 + 4*(x - pi/8), 4*x - pi/2 + 1)
# example 3
d = 5 + 2*sin(pi*t/6)
dd = diff(d, t)
assert Z(dd, pi/3*cos(pi*t/6)) and Z(2*pi/6, pi/3)
r2 = dd.subs(t, 2); assert Z(r2, pi/6) and round(float(r2), 2) == 0.52
assert dd.subs(t, 12) == pi/3 and dd.subs(t, 0) == pi/3 and round(float(pi/3), 2) == 1.05
assert max(float(dd.subs(t, v)) for v in [i/10 for i in range(0, 121)]) <= float(pi/3) + 1e-12
assert d.subs(t, 0) == 5 and d.subs(t, 3) == 7 and d.subs(t, 9) == 3   # midway between low 3 and high 7
# mistakes
assert Z(diff(5*cos(x), x), -5*sin(x))
assert Z(diff(sin(x**2), x), 2*x*cos(x**2)) and not Z(diff(sin(x**2), x), cos(x**2))
# exam
ye = x + 2*cos(x)
de = diff(ye, x)
assert Z(de, 1 - 2*sin(x))
sols = solveset(de, x, Interval(0, 2*pi)); assert sols == {pi/6, 5*pi/6}, sols
assert de.subs(x, 0) == 1 and de.subs(x, pi/2) == -1 and de.subs(x, pi) == 1
assert diff(ye, x, 2).subs(x, pi/6) < 0 < diff(ye, x, 2).subs(x, 5*pi/6)
ymax, ymin = ye.subs(x, pi/6), ye.subs(x, 5*pi/6)
assert Z(ymax, pi/6 + sqrt(3)) and Z(ymin, 5*pi/6 - sqrt(3))
assert round(float(ymax), 2) == 2.26 and round(float(ymin), 2) == 0.89
assert Z(2*cos(pi/6), sqrt(3))
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
assert S.YT["title"].startswith("Differentiating Sin, Cos and Tan")
print("CAL13 check: all values and anchors OK")
