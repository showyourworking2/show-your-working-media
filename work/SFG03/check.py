import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import SFG03 as S
x = symbols("x", real=True); R = Rational
PTS = (R(17, 10), R(23, 10), R(29, 10))
def z(e, pts=PTS): return simplify(e) == 0 or all(abs(N(e.subs(x, p))) < 1e-12 for p in pts)
def anti(F, f, pts=PTS): return z(diff(F, x) - f, pts)
def quad(f, a, b, v): return abs(N(Integral(f, (x, a, b))) - N(v)) < 1e-9
f = lambda t: t**2-4*t+3
assert solve(f(x), x) == [1, 3] and expand((x-1)*(x-3)) == f(x) and f(0) == 3 and f(2) == -1 == 4-8+3 and solve(diff(f(x), x), x) == [2]
assert minimum(f(x), x, S_ := Interval(-oo, oo)) == -1
sm = [R(k, 50) for k in range(-300, 301)]
assert min(abs(f(t)) for t in sm) == 0 and min(f(abs(t)) for t in sm) == -1 and [t for t in sm if f(abs(t)) == -1] == [-2, 2] and [t for t in sm if f(abs(t)) == 0] == [-3, -1, 1, 3]
assert all(f(abs(t)) == t**2-4*abs(t)+3 for t in sm)
h = x+1/x; assert sorted(solve(diff(h, x), x)) == [-1, 1] and h.subs(x, 1) == 2 and h.subs(x, -1) == -2 and h.subs(x, 2) == R(5, 2)
assert limit(h, x, 0, "+") == oo and limit(h-x, x, oo) == 0 and diff(h, x, 2).subs(x, 1) > 0 > diff(h, x, 2).subs(x, -1)
assert all((t+1/t >= 2) if t > 0 else (t+1/t <= -2) for t in sm if t != 0)
assert f(-2) == 15 == abs(f(-2)) and f(abs(-2)) == -1
assert solveset(x >= 0, x, Reals).intersect(solveset(4-x >= 0, x, Reals)) == Interval(0, 4)
g = lambda t: t**2-2*t-3
assert expand((x-3)*(x+1)) == g(x) and solve(g(x), x) == [-1, 3] and g(1) == -4 and solve(diff(g(x), x), x) == [1]
def nsol(k): return len({r for e in (g(x)-k, g(x)+k) for r in solve(e, x) if r.is_real})
assert [nsol(k) for k in (0, R(1, 100), 2, R(399, 100), 4, 5)] == [2, 4, 4, 4, 3, 2]
assert [t for t in sm if g(abs(t)) == -3] == [-2, 0, 2]
assert z(diff(x+1/x, x) - (1-1/x**2))
structure(S); print("SFG03 check: OK")
