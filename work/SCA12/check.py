import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import SCA12 as S
R = Rational
x, y, r, h, t = symbols("x y r h t", positive=True)
def eu(f, a, b, h, n):
    for _ in range(n): b += h*f(a, b); a += h
    return b
F = lambda a, b: a+b
v = symbols("v", real=True); g = 2*exp(v)-v-1; assert simplify(diff(g, v)-v-g) == 0 and g.subs(v, 0) == 1
assert [F(0, 1), F(1, 1), F(1, -1)] == [1, 2, 0] and eu(F, 0, R(1), R(1, 2), 1) == R(3, 2) and eu(F, 0, R(1), R(1, 2), 2) == R(5, 2)
assert round(eu(F, 0, 1, .1, 10), 2) == 3.19 and round(eu(F, 0, 1, .01, 100), 2) == 3.41 and round(2*math.e-2, 2) == 3.44
G = lambda a, b: a*b; assert eu(G, R(1), R(2), R(1, 10), 1) == R(22, 10) and eu(G, R(1), R(2), R(1, 10), 2) == R(2442, 1000) and 2*math.exp(.22) > 2.442
K = lambda a, b: a-b; assert K(2, -1) == 3 and eu(K, 0, R(2), R(1, 2), 1) == 1 and eu(K, 0, R(2), R(1, 2), 2) == R(3, 4)
g = v-1+3*exp(-v); assert simplify(diff(g, v)-v+g) == 0 and g.subs(v, 0) == 2 and simplify(g.subs(v, 1)-3*exp(-1)) == 0 and round(3/math.e, 2) == 1.10 and simplify(diff(g, v, 2)-3*exp(-v)) == 0
structure(S); print("SCA12 check: OK")
