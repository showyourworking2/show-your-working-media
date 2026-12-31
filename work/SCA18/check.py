import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import SCA18 as S
x, y, t = symbols("x y t", real=True); R = Rational
z = lambda e: simplify(e) == 0
SM = [R(k, 20) for k in range(-200, 201)]
def solset(cond, f, skip=()):
    """The claimed solution set f agrees with the inequality cond at every sample (skip = undefined points)."""
    return all(bool(cond(s)) == bool(f(s)) for s in SM if s not in skip)
def d(X, Y): return simplify(diff(Y, t)/diff(X, t))
assert d(2*t, t**2) == t and diff(t**2, t).subs(t, 3) == 6 and diff(x**2/4, x).subs(x, 6) == 3 and z((2*t)**2/4 - t**2)
X, Y = t**2+1, t**3-3*t
assert z(d(X, Y) - (3*t**2-3)/(2*t)) and d(X, Y).subs(t, 2) == R(9, 4) and (X.subs(t, 2), Y.subs(t, 2)) == (5, 2) and expand(4*(2+R(9, 4)*(x-5))) == 9*x-37
assert solve(diff(Y, t), t) == [-1, 1] and [(X.subs(t, s), Y.subs(t, s)) for s in (1, -1, 0)] == [(2, -2), (2, 2), (1, 0)] and diff(Y, t).subs(t, 0) != 0
assert (X.subs(t, sqrt(3)), Y.subs(t, sqrt(3))) == (X.subs(t, -sqrt(3)), Y.subs(t, -sqrt(3)))
X, Y = 4*cos(t), 3*sin(t); m = (diff(Y, t)/diff(X, t)).subs(t, pi/4)
px, py = X.subs(t, pi/4), Y.subs(t, pi/4)
assert z(m + R(3, 4)) and z(px-2*sqrt(2)) and z(py-3*sqrt(2)/2) and z(8*px-6*py-7*sqrt(2)) and R(8, 6) == R(4, 3) == -1/simplify(m)
p = symbols("p"); assert d(4*t, 2*t**2) == t and expand(p*(x-4*p)+2*p**2 - (p*x-2*p**2)) == 0
assert solve([y-(x-2), y-(3*x-18)], [x, y]) == {x: 8, y: 6}
structure(S); print("SCA18 check: OK")
