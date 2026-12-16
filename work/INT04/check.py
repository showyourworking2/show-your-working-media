"""INT04: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import symbols, integrate, Rational as R, sqrt, solve, simplify
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import INT04 as S
from common_checks import structure
x, k = symbols("x k", positive=True)
# hook
assert integrate(3*x**2, (x, -1, 2)) == 9 and (8 - 1) == 7 and 2**3 == 8 and (-1)**3 == -1 and 8 - (-1) == 9
# ex1
F = x**2 + 2*sqrt(x)
assert simplify(F.diff(x) - (2*x + 1/sqrt(x))) == 0
assert F.subs(x, 4) == 20 and F.subs(x, 1) == 3 and integrate(2*x + 1/sqrt(x), (x, 1, 4)) == 17
# ex2
assert 5 + (-3) == 2 and -5 == -5 and 3*5 - 2*4 == 7
# ex3
kk = symbols("kk")
assert set(solve(kk**2 + kk - 6, kk)) == {-3, 2} and integrate(2*x + 1, (x, 0, 2)) == 6
assert integrate(2*x + 1, (x, 0, k)).subs(k, 2) == 6
# mistakes
assert integrate(2*x, (x, 1, 3)) == 8 and (1 - 9) == -8
# exam
G = 2*x**3 + 4/x
assert simplify(G.diff(x) - (6*x**2 - 4/x**2)) == 0
assert G.subs(x, 2) == 18 and G.subs(x, 1) == 6 and integrate(6*x**2 - 4/x**2, (x, 1, 2)) == 12
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
assert S.YT["title"].startswith("Definite")
print("INT04 check: all values and anchors OK")
