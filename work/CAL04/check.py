import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import CAL04 as S
R = Rational; x, h, r = symbols("x h r", positive=True); X = symbols("X", real=True)
z0 = lambda e: simplify(e) == 0
def nf(z): return 0.5 * (1 + math.erf(z / 2 ** 0.5))
def nq(p):
    a, b = -9.0, 9.0
    for _ in range(200):
        m = (a + b) / 2; a, b = (m, b) if nf(m) < p else (a, m)
    return a
def tan_(f, a): m = diff(f, X).subs(X, a); return expand(f.subs(X, a)+m*(X-a)), m
t, m = tan_(X**2, 1); assert t == 2*X-1 and t.subs(X, 3) == 5
t, m = tan_(X**3-4*X+1, 2); assert t == 8*X-15 and m == 8
g = sqrt(x); m = diff(g, x).subs(x, 4); assert m == R(1, 4) and expand(2-1/m*(X-4)) == -4*X+18
c = X**3-3*X**2+2; assert set(solve(diff(c, X)-9, X)) == {3, -1} and c.subs(X, 3) == 2 and c.subs(X, -1) == -2
q = X**2-4*X+5; t, m = tan_(q, 3); n = expand(2-(X-3)/m); assert t == 2*X-4 and n == -X/2+R(7, 2) and solve(t, X) == [2] and solve(n, X) == [7] and R(1, 2)*5*2 == 5
w = X**2/2; assert w.subs(X, 1.5) == 1.125 and diff(w, X).subs(X, 1.5) == 1.5
structure(S); print("CAL04 check: OK")
