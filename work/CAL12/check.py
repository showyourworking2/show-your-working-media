"""CAL12: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import symbols, exp, diff, simplify, E, log, Rational as R, solve, sqrt, Function, together, factor
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import CAL12 as S
from common_checks import structure
x = symbols("x", positive=True)
y = symbols("y", real=True)
Z = lambda a, b: simplify(a - b) == 0
# hook / back to hook
assert Z(diff(log(5*x), x), 1/x)
assert Z(diff(5*x, x)/(5*x), 1/x)
assert Z(log(5*x) - log(x), log(5)) and diff(log(5), x) == 0
assert diff(log(5*x), x).subs(x, 1) == 1 and R(1, 5) == R(2, 10)        # wrong 1/(5x) at x=1 is 0.2
# idea
assert Z(diff(log(x), x), 1/x)
assert exp(0) == 1 and diff(exp(y), y).subs(y, 0) == 1 and log(1) == 0 and diff(log(x), x).subs(x, 1) == 1
assert exp(1) == E and diff(exp(y), y).subs(y, 1) == E and log(E) == 1 and Z(diff(log(x), x).subs(x, E), 1/E)
assert Z(exp(log(x)), x)                                                # inverse
assert Z(1/diff(exp(y), y).subs(y, log(x)), 1/x)                       # dx/dy = e^y = x, flip
# rules
f = Function("f")
assert Z(diff(log(f(x)), x), diff(f(x), x)/f(x))
a, b, n = symbols("a b n", positive=True)
from sympy import expand_log
assert expand_log(log(a*b), force=True) == log(a) + log(b)
assert expand_log(log(a/b), force=True) == log(a) - log(b)
assert expand_log(log(a**n), force=True) == n*log(a)
# example 1 (domain x > 2/3 includes x = 1)
y1 = 4*log(x) + log(3*x - 2)
d1 = diff(y1, x)
assert Z(d1, 4/x + 3/(3*x - 2)) and d1.subs(x, 1) == 7
# example 2
y2 = log(x**3/(2*x + 1))
assert Z(expand_log(y2, force=True), 3*log(x) - log(2*x + 1))
d2 = diff(y2, x)
assert Z(d2, 3/x - 2/(2*x + 1)) and Z(3*(2*x + 1) - 2*x, 4*x + 3) and Z(d2, (4*x + 3)/(x*(2*x + 1)))
# example 3
y3 = x - 2*log(x)
d3 = diff(y3, x)
assert Z(d3, 1 - 2/x) and solve(d3, x) == [2]
assert Z(y3.subs(x, 2), 2 - 2*log(2)) and round(float(y3.subs(x, 2)), 2) == 0.61
assert d3.subs(x, 1) == -1 and d3.subs(x, 4) == R(1, 2)
assert diff(y3, x, 2).subs(x, 2) > 0
# mistakes
assert Z(diff(log(x**2 + 1), x), 2*x/(x**2 + 1)) and not Z(diff(log(x**2 + 1), x), 1/(x**2 + 1))
assert Z(diff(log(x + 3), x), 1/(x + 3)) and not Z(log(x + 3), log(x) + log(3))
# exam
ye = log(sqrt(4*x + 1))
assert Z(expand_log(ye, force=True), log(4*x + 1)/2)
de = diff(ye, x)
assert Z(de, R(1, 2)*4/(4*x + 1)) and Z(de, 2/(4*x + 1))
m = de.subs(x, 2); y0 = ye.subs(x, 2)
assert m == R(2, 9) and Z(y0, log(9)/2) and Z(y0, log(3))
X = symbols("X")
tan = R(2, 9)*X - R(4, 9) + log(3)
assert Z(tan, log(3) + m*(X - 2)) and Z(tan.subs(X, 2), log(3)) and R(2, 9)*2 == R(4, 9)
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
assert S.YT["title"].startswith("Differentiating Logarithms")
print("CAL12 check: all values and anchors OK")
