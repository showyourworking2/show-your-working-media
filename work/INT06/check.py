"""INT06: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import symbols, integrate, Rational as R, solve, exp, E, factor, simplify
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import INT06 as S
from common_checks import structure
x = symbols("x")
d = x - x**2
assert integrate(d, (x, 0, 2)) == R(-2, 3) and set(solve(d, x)) == {0, 1}
a1, a2 = integrate(d, (x, 0, 1)), integrate(-d, (x, 1, 2))
assert a1 == R(1, 6) and a2 == R(5, 6) and a1 + a2 == 1
assert R(1, 2) - R(1, 3) == R(1, 6) and R(2, 3) + R(1, 6) == R(5, 6)
f, g = x + 2, x**2
assert set(solve(f - g, x)) == {-1, 2} and f.subs(x, 0) > g.subs(x, 0)
F = x**2/2 + 2*x - x**3/3
assert F.subs(x, 2) == R(10, 3) and F.subs(x, -1) == R(-7, 6) and F.subs(x, 2) - F.subs(x, -1) == R(9, 2)
assert integrate(f - g, (x, -1, 2)) == R(9, 2)
c = x**3 - x
assert set(solve(c, x)) == {-1, 0, 1}
b1, b2 = integrate(x - x**3, (x, 0, 1)), integrate(x**3 - x, (x, -1, 0))
assert b1 == R(1, 4) and b2 == R(1, 4) and b1 + b2 == R(1, 2) and R(1, 2) - R(1, 4) == R(1, 4)
assert (R(-1, 8) > R(-1, 2))  # cubic above line on (-1, 0)
ar = integrate(exp(x) - exp(-x), (x, 0, 1))
assert simplify(ar - (E + 1/E - 2)) == 0 and (exp(x) + exp(-x)).subs(x, 0) == 2
p, q = x**2 - 2*x, 4 - x**2
assert set(solve(p - q, x)) == {-1, 2} and simplify(2*x**2 - 2*x - 4 - 2*(x - 2)*(x + 1)) == 0
assert q.subs(x, 0) == 4 and p.subs(x, 0) == 0
assert simplify((q - p) - (4 + 2*x - 2*x**2)) == 0
G = 4*x + x**2 - 2*x**3/3
assert G.subs(x, 2) == R(20, 3) and G.subs(x, -1) == R(-7, 3) and G.subs(x, 2) - G.subs(x, -1) == 9
assert integrate(q - p, (x, -1, 2)) == 9
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
assert S.YT["title"].startswith("Area")
print("INT06 check: all values and anchors OK")
