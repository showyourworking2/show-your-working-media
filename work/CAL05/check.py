import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import CAL05 as S
R = Rational; x, h, r = symbols("x h r", positive=True); X = symbols("X", real=True)
z0 = lambda e: simplify(e) == 0
def nf(z): return 0.5 * (1 + math.erf(z / 2 ** 0.5))
def nq(p):
    a, b = -9.0, 9.0
    for _ in range(200):
        m = (a + b) / 2; a, b = (m, b) if nf(m) < p else (a, m)
    return a
f = X**3-3*X**2-9*X+5; d = diff(f, X); assert z0(d-3*(X-3)*(X+1)) and [d.subs(X, v) for v in (-2, -1, 0, 3, 4)] == [15, 0, -9, 0, 15] and f.subs(X, -1) == 10 and f.subs(X, 3) == -22
f = X**3-3*X+2; assert z0(f-(X-1)**2*(X+2)) and f.subs(X, -1) == 4 and f.subs(X, 1) == 0 and diff(f, X, 2).subs(X, -1) < 0
a, b = symbols("a b"); f = X**3+a*X**2+b*X; s = solve([f.subs(X, 2)+20, diff(f, X).subs(X, 2)], [a, b]); assert s == {a: 1, b: -16}
f = X**4-4*X**3; d = diff(f, X); assert z0(d-4*X**2*(X-3)) and d.subs(X, -1) < 0 and d.subs(X, 1) < 0 and d.subs(X, 4) > 0 and f.subs(X, 3) == -27
f = 2*X**3-3*X**2-12*X+5; d = diff(f, X); assert z0(d-6*(X-2)*(X+1)) and [sign(d.subs(X, v)) for v in (-2, 0, 3)] == [1, -1, 1]
assert [f.subs(X, v) for v in (-1, 2, -2, 4)] == [12, -15, 1, 37] and maximum(f, X, Interval(-2, 4)) == 37
import numpy as np
nr = lambda k: sum(abs(r.imag) < 1e-9 for r in np.roots([2, -3, -12, 5-k])); assert nr(-14.9) == 3 == nr(11.9) and nr(-15.1) == 1 == nr(12.1)
assert set(solve(3*X**2-6*X, X)) == {0, 2}
structure(S); print("CAL05 check: OK")
g = diff(X**3-3*X+2, X); assert [g.subs(X, v) for v in (-2, 0, 2)] == [9, -3, 9] and [d.subs(X, v) for v in (-2, 0, 3)] == [24, -12, 24]
