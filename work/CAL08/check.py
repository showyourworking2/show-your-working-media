"""CAL08: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import symbols, sin, cos, exp, log, sqrt, diff, simplify, solveset, Interval, Function, Rational as R, S as SS, N, oo
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import CAL08 as S
from common_checks import structure
x, n = symbols("x n", real=True)
Z = lambda a, b: simplify(a - b) == 0
# hook / idea
y = (3*x + 2)**5
d = diff(y, x)
assert Z(d, 15*(3*x + 2)**4) and not Z(d, 5*(3*x + 2)**4) and Z(5*(3*x+2)**4*3, 15*(3*x+2)**4)
# back to the hook numerics
f0 = y.subs(x, 0); f1 = y.subs(x, R(1, 1000))
assert f0 == 32 and round(float(f1), 2) == 32.24
assert round(float((f1 - f0)/R(1, 1000)), -1) == 240 and round(float(f1 - f0), 2) == 0.24
assert d.subs(x, 0) == 240 and 15*16 == 240 and 5*(2**4) == 80
# rules
f = Function("f")
assert Z(diff(f(x)**n, x), n*f(x)**(n-1)*diff(f(x), x))
assert Z(diff(exp(f(x)), x), diff(f(x), x)*exp(f(x)))
assert Z(diff(log(f(x)), x), diff(f(x), x)/f(x))
assert Z(diff(sin(f(x)), x), diff(f(x), x)*cos(f(x)))
# example 1
d1 = diff((x**2 + 1)**4, x)
assert Z(d1, 8*x*(x**2 + 1)**3) and Z(4*2*x, 8*x) and d1.subs(x, 1) == 64 and (1 + 1)**3 == 8
# example 2
y2 = sqrt(4*x + 1)
d2 = diff(y2, x)
assert Z(d2, 2/sqrt(4*x + 1)) and Z(R(1, 2)*4, 2)
assert y2.subs(x, 2) == 3 and d2.subs(x, 2) == R(2, 3) and 4*2 + 1 == 9
assert Z(3 + R(2, 3)*(x - 2), R(2, 3)*x + R(5, 3))
# example 3
d3 = diff(exp(sin(3*x)), x)
assert Z(d3, 3*cos(3*x)*exp(sin(3*x))) and d3.subs(x, 0) == 3 and cos(0) == 1 and exp(sin(0)) == 1
# mistakes
assert Z(diff((2*x + 1)**3, x), 6*(2*x + 1)**2) and not Z(diff((2*x + 1)**3, x), 3*(2*x + 1)**2)
assert Z(diff(log(x**2 + 3), x), 2*x/(x**2 + 3)) and not Z(diff(log(x**2 + 3), x), 1/(x**2 + 3))
# exam
ye = (x**2 - 4*x + 5)**3
de = diff(ye, x)
assert Z(de, 3*(x**2 - 4*x + 5)**2*(2*x - 4))
assert Z(x**2 - 4*x + 5, (x - 2)**2 + 1)
assert solveset(de, x, SS.Reals) == {2}
assert ye.subs(x, 2) == 1
assert de.subs(x, 1) < 0 < de.subs(x, 3) and diff(ye, x, 2).subs(x, 2) > 0
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
assert S.YT["title"].startswith("The Chain Rule")
print("CAL08 check: all values and anchors OK")
