"""CAL03: recompute every value shown or spoken; check anchors/packaging."""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import CAL03 as S
from common_checks import structure
from sympy import symbols, Rational as R, diff, sqrt, cbrt, simplify, expand, limit
x, h, n = symbols("x h n", positive=True)
eq = lambda a, b: simplify(a - b) == 0
# hook / back to hook
y = 4*sqrt(x) - 3/x**2
assert eq(diff(y, x), 2/sqrt(x) + 6/x**3)
assert eq(diff(4*x**R(1, 2), x), 2*x**R(-1, 2)) and eq(diff(-3*x**-2, x), 6*x**-3)
# the idea: first principles pattern
for k, d in ((2, 2*x), (3, 3*x**2), (4, 4*x**3)):
    assert eq(limit(((x + h)**k - x**k)/h, h, 0), d) and eq(diff(x**k, x), d)
assert eq(diff(x**n, x), n*x**(n - 1))
# rules
assert diff(5*x**3, x) == 15*x**2 and 5*3 == 15 and diff(7, x) == 0
# notation
assert diff(x**2, x) == 2*x and (2*x).subs(x, 3) == 6 and 3**2 == 9
assert (6*x - 9).subs(x, 3) == 9   # tangent through (3, 9), gradient 6
# example 1
f = 2*x**4 - 5*x**3 + x - 7
fp = diff(f, x); assert expand(fp - (8*x**3 - 15*x**2 + 1)) == 0
assert diff(2*x**4, x) == 8*x**3 and diff(-5*x**3, x) == -15*x**2 and diff(x, x) == 1
X = symbols("X"); fpX = 8*X**3 - 15*X**2 + 1
assert fpX.subs(X, -1) == -22 and 8*(-1)**3 == -8 and 15*(-1)**2 == 15
# example 2
y2 = 2/x**3 + 9*cbrt(x)
assert eq(diff(y2, x), -6/x**4 + 3/cbrt(x**2))
assert eq(diff(2*x**-3, x), -6*x**-4) and eq(diff(9*x**R(1, 3), x), 3*x**R(-2, 3)) and 9*R(1, 3) == 3
# mistakes
assert eq(diff(x**-2, x), -2*x**-3) and not eq(diff(x**-2, x), -2*x**-1)
assert expand((X + 3)*(2*X - 1)) == 2*X**2 + 5*X - 3 and diff((X + 3)*(2*X - 1), X) == 4*X + 5
# exam
g = (x**2 - 3*x)/sqrt(x)
assert eq(g, x**R(3, 2) - 3*x**R(1, 2))
gp = diff(g, x); assert eq(gp, R(3, 2)*x**R(1, 2) - R(3, 2)*x**R(-1, 2))
assert 4**R(1, 2) == 2 and 4**R(-1, 2) == R(1, 2)
assert simplify(gp.subs(x, 4)) == R(9, 4) == 3 - R(3, 4) and R(3, 2)*2 == 3 and R(3, 2)*R(1, 2) == R(3, 4) and float(R(9, 4)) == 2.25
structure(S); print("CAL03 check: all values and anchors OK")
