"""PRB11: recompute with sympy; check anchors/packaging."""
import sys, os
from sympy import Rational as R, symbols, integrate, solve, simplify
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import PRB11 as S
from common_checks import structure
x, k, t = symbols("x k t", positive=True)
assert solve(integrate(k*x, (x, 0, 3)) - 1, k) == [R(2,9)]
kk = solve(integrate(k*x*(2-x), (x, 0, 2)) - 1, k)[0]
assert kk == R(3,4) and integrate(kk*x*(2-x), (x, 0, 1)) == R(1,2)
assert integrate(x*(2-x), x) == x**2 - x**3/3 and integrate(x*(2-x), (x, 0, 2)) == R(4,3)
assert integrate(3*x**2/8, (x, 0, 2)) == 1 and integrate(3*x**2/8, (x, 1, 2)) == R(7,8)
F = integrate(2*t, (t, 0, x)); assert F == x**2
assert F.subs(x, R(8,10)) - F.subs(x, R(5,10)) == R(39,100)
kk = solve(integrate(k*(4-x), (x, 0, 4)) - 1, k)[0]
assert kk == R(1,8) and integrate(kk*(4-x), (x, 0, 1)) == R(7,16) and integrate(kk*(4-x), (x, 1, 3)) == R(1,2)
assert integrate(4-x, (x, 0, 1)) == R(7,2) and integrate(4-x, (x, 1, 3)) == 4 and 4*3 - R(9,2) == R(15,2)
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("PRB11 check: all values and anchors OK")
