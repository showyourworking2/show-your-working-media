"""CAL17: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import symbols, integrate, diff, simplify, solveset, sqrt, Rational as R, S as SS
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import CAL17 as S
from common_checks import structure
x, c = symbols("x c", positive=True)
Z = lambda a, b: simplify(a - b) == 0
# hook
g = 6*x**2 - 2*x; F = integrate(g, x)
assert Z(F, 2*x**3 - x**2); f = F + 4
assert f.subs(x, 1) == 5 and Z(diff(f, x), g) and f.subs(x, 0) == 4
# idea
assert Z(diff(x**2 + 2, x), 2*x) and Z(diff(x**2 - 2, x), 2*x)
# ex1
g1 = 3*x**2 - 4*x + 5; F1 = integrate(g1, x); assert Z(F1, x**3 - 2*x**2 + 5*x)
assert F1.subs(x, 2) == 10 and 8 - 8 + 10 == 10 and 9 - 10 == -1
f1 = F1 - 1; assert f1.subs(x, 2) == 9 and Z(diff(f1, x), g1)
# ex2
g2 = 6*sqrt(x) + 2/x**2; F2 = integrate(g2, x)
assert Z(F2, 4*x**R(3, 2) - 2/x) and R(3, 2) == R(1, 2) + 1 and 6/R(3, 2) == 4 and -2 + 1 == -1 and 2/(-1) == -2
f2 = F2 + 3; assert f2.subs(x, 1) == 5 and 4 - 2 + 3 == 5 and Z(diff(f2, x), g2)
# ex3
g3 = 2*x - 6; F3 = integrate(g3, x); assert Z(F3, x**2 - 6*x)
assert set(solveset(g3, x, SS.Reals)) == {3} and F3.subs(x, 3) == -9 and -9 + 10 == 1
f3 = F3 + 10; assert f3.subs(x, 3) == 1 and diff(f3, x, 2) == 2 and 9 - 18 == -9
# exam
g4 = (x + 1)*(3*x - 1); assert Z(g4, 3*x**2 + 2*x - 1)
F4 = integrate(g4, x); assert Z(F4, x**3 + x**2 - x); f4 = F4 + 3
assert F4.subs(x, 2) == 10 and f4.subs(x, 2) == 13 and 8 + 4 - 2 == 10 and Z(diff(f4, x), g4)
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
assert S.YT["title"].startswith("Antidifferentiation")
print("CAL17 check: all values and anchors OK")
