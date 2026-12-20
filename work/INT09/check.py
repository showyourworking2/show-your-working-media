"""INT09: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import symbols, integrate, diff, simplify, exp, E, Rational as R
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import INT09 as S
from common_checks import structure
x = symbols("x")
Z = lambda p, q: simplify(p - q) == 0
assert integrate(x**2, (x, 0, 3)) == 9 and integrate(x**2, (x, 0, 3))/3 == 3
f = 3*x**2 + 2
assert integrate(f, (x, 1, 3)) == 30 and integrate(f, (x, 1, 3))/2 == 15 and (27 + 6, 1 + 2) == (33, 3)
assert Z(diff((x**2 + 1)**5, x), 10*x*(x**2 + 1)**4) and Z(diff((x**2 + 1)**5/10, x), x*(x**2 + 1)**4)
assert Z(diff(exp(x**2), x), 2*x*exp(x**2)) and integrate(x*exp(x**2), (x, 0, 1)) == (E - 1)/2
g = x*exp(2*x)
assert Z(diff(g, x), exp(2*x) + 2*x*exp(2*x))
F = x*exp(2*x)/2 - exp(2*x)/4
assert Z(diff(F, x), g) and Z(F.subs(x, 1) - F.subs(x, 0), (E**2 + 1)/4)
assert Z(F.subs(x, 1), E**2/4) and F.subs(x, 0) == R(-1, 4) and Z(integrate(g, (x, 0, 1)), (E**2 + 1)/4)
assert Z(integrate(2*x*exp(2*x), x), x*exp(2*x) - exp(2*x)/2)
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
assert S.YT["title"].startswith("Average")
print("INT09 check: all values and anchors OK")
