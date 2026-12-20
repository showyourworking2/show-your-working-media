"""INT05: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import symbols, integrate, Rational as R, sin, pi, solve, Abs, factor
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import INT05 as S
from common_checks import structure
x = symbols("x")
f = x**2 - 4
assert integrate(f, (x, 0, 3)) == -3 and set(solve(f, x)) == {-2, 2}
a1, a2 = integrate(f, (x, 0, 2)), integrate(f, (x, 2, 3))
assert a1 == R(-16, 3) and a2 == R(7, 3) and abs(a1) + abs(a2) == R(23, 3)
assert (x**3/3 - 4*x).subs(x, 2) == R(-16, 3)
g = x**2 - 3*x
assert set(solve(g, x)) == {0, 3} and integrate(g, (x, 0, 3)) == R(-9, 2) and (x**3/3 - 3*x**2/2).subs(x, 3) == R(-9, 2) and 9 - R(27, 2) == R(-9, 2)
h = x**3 - x
assert set(solve(h, x)) == {-1, 0, 1} and integrate(h, (x, -1, 0)) == R(1, 4) and integrate(h, (x, 0, 1)) == R(-1, 4)
assert integrate(h, (x, -1, 1)) == 0 and R(1, 4) + R(1, 4) == R(1, 2)
assert integrate(sin(x), (x, 0, pi)) == 2 and integrate(sin(x), (x, pi, 2*pi)) == -2 and integrate(sin(x), (x, 0, 2*pi)) == 0
k = x**3 - 4*x
assert factor(k) == x*(x - 2)*(x + 2)
b1, b2 = integrate(k, (x, 0, 2)), integrate(k, (x, 2, 3))
assert b1 == -4 and b2 == R(25, 4) and b1 + b2 == R(9, 4) and abs(b1) + abs(b2) == R(41, 4)
assert R(81, 4) - 18 == R(9, 4) and R(9, 4) + 4 == R(25, 4) and 4 - 8 == -4
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
assert S.YT["title"].startswith("Area")
print("INT05 check: all values and anchors OK")
