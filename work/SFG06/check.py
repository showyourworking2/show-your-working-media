import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import SFG06 as S
x, y, t = symbols("x y t", real=True); R = Rational
z = lambda e: simplify(e) == 0
SM = [R(k, 20) for k in range(-200, 201)]
def solset(cond, f, skip=()):
    """The claimed solution set f agrees with the inequality cond at every sample (skip = undefined points)."""
    return all(bool(cond(s)) == bool(f(s)) for s in SM if s not in skip)
h = lambda s: (s+1)/(s-2)
assert h(R(0)) == -R(1, 2) and solve(Eq(x+1, 2*(x-2)), x) == [5]
assert expand((x+1)-2*(x-2)) == 5-x and solset(lambda s: h(s) >= 2, lambda s: 2 < s <= 5, (2,))
assert expand(x*(x-3)*(x+2)) == x**3-x**2-6*x and solset(lambda s: s**3-s**2-6*s > 0, lambda s: -2 < s < 0 or s > 3)
assert solset(lambda s: abs(2*s-3) < 5, lambda s: -1 < s < 4) and solset(lambda s: abs(2*s-3) >= 5, lambda s: s <= -1 or s >= 4)
assert solve(Eq(x-1, x/2+1), x) == [4] and solve(Eq(1-x, x/2+1), x) == [0] and solset(lambda s: abs(s-1) <= s/2+1, lambda s: 0 <= s <= 4)
assert solset(lambda s: (s-1)**2*(s-4) > 0, lambda s: s > 4)
assert expand(x*(x+1)-6 - (x+3)*(x-2)) == 0 and expand(x*(x+1)**2 - 6*(x+1) - (x+1)*(x+3)*(x-2)) == 0
assert solset(lambda s: 6/(s+1) <= s, lambda s: -3 <= s < -1 or s >= 2, (-1,))
structure(S); print("SFG06 check: OK")
