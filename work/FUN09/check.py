"""FUN09: recompute every value shown or spoken; check anchors/packaging."""
import sys, os
from sympy import symbols, div, expand, factor, Rational as R, solve, Poly, nroots
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import FUN09 as S
from common_checks import structure
x, a, b = symbols("x a b")

assert 17 == 5 * 3 + 2
# long division
P = x**3 - 4*x**2 + x + 7
q, r = div(P, x - 2, x)
assert q == x**2 - 2*x - 3 and r == 1
assert expand(P - x**2*(x - 2)) == -2*x**2 + x + 7 and expand(x**2*(x - 2)) == x**3 - 2*x**2
assert expand(-2*x*(x - 2)) == -2*x**2 + 4*x and expand(-2*x**2 + x + 7 - (-2*x**2 + 4*x)) == -3*x + 7
assert expand(-3*(x - 2)) == -3*x + 6 and expand(-3*x + 7 - (-3*x + 6)) == 1
# remainder theorem
assert P.subs(x, 2) == 8 - 16 + 2 + 7 == 1
assert P.subs(x, -2) == -8 - 16 - 2 + 7 == -19 and div(P, x + 2, x)[1] == -19
assert div(P, 2*x - 1, x)[1] == P.subs(x, R(1, 2))       # (ax - b) -> P(b/a)
# example 1
E1 = x**3 - 2*x**2 - 5*x + 6
assert E1.subs(x, 1) == 1 - 2 - 5 + 6 == 0
assert div(E1, x - 1, x) == (x**2 - x - 6, 0)
assert expand((x - 3)*(x + 2)) == x**2 - x - 6 and expand((x - 1)*(x - 3)*(x + 2)) == E1
# hook
Hk = 2*x**3 - 3*x**2 - 11*x + 6
assert [Hk.subs(x, t) for t in (1, -1, 2)] == [-6, 12, -12]
assert Hk.subs(x, -2) == -16 - 12 + 22 + 6 == 0 and 2*(-2)**3 == -16 and -3*4 == -12 and -11*-2 == 22
assert div(Hk, x + 2, x) == (2*x**2 - 7*x + 3, 0)
assert expand((2*x - 1)*(x - 3)) == 2*x**2 - 7*x + 3 and expand((x + 2)*(2*x - 1)*(x - 3)) == Hk
assert sorted(solve(Hk, x)) == [-2, R(1, 2), 3]
from sympy import gcd_terms
assert factor(Hk) == factor((x - 3)*(2*x - 1)*(x + 2))
# exam
Pe = x**3 + a*x**2 + b*x + 12
e1 = expand(Pe.subs(x, 2)); e2 = expand(Pe.subs(x, -1))
assert e1 == 8 + 4*a + 2*b + 12 and e2 == -1 + a - b + 12
assert expand(e1 / 2) == 2*a + b + 10 and expand(e2 - 18) == a - b - 7
sol = solve([e1, e2 - 18], [a, b]); assert sol == {a: -1, b: -8}
Pf = Pe.subs(sol)
assert Pf == x**3 - x**2 - 8*x + 12 and div(Pf, x - 2, x) == (x**2 + x - 6, 0)
assert expand((x + 3)*(x - 2)) == x**2 + x - 6 and expand((x - 2)**2*(x + 3)) == Pf
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("FUN09 check: all values and anchors OK")
