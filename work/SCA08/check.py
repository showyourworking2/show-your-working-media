import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import SCA08 as S
R = Rational
x, y, r, h, t = symbols("x y r h t", positive=True)
I = lambda f, v, a, b: integrate(expand(f), (v, a, b))
assert I(x, x, 0, 4) == 8 and I(y-1, y, 1, 4) == R(9, 2)
X = symbols("X"); F = X**3/3+2*X**2+4*X-X**5/5; assert diff(F, X).expand() == ((X+2)**2-X**4).expand() and F.subs(X, 2) == R(184, 15) and F.subs(X, -1) == R(-32, 15) and F.subs(X, 2)-F.subs(X, -1) == R(72, 5) and set(solve(X**2-X-2)) == {-1, 2}
a, b = I(x**2-x**4, x, 0, 1), I((x-x**2)**2, x, 0, 1); assert a == R(2, 15) and b == R(1, 30) and a/b == 4
A = I((4-x**2)**2, x, 0, 2); C = I((4-2*x)**2, x, 0, 2); assert A == R(256, 15) == 32-R(64, 3)+R(32, 5) and I(4-y, y, 0, 4) == 8 and C == R(32, 3) == R(160, 15) and A-C == R(32, 5)
structure(S); print("SCA08 check: OK")
