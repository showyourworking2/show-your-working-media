"""FUN16: recompute every value shown or spoken; check anchors/packaging."""
import sys, os
from sympy import symbols, sqrt, Rational as R, expand, simplify, solve, Eq, S as SS, Interval, oo, limit, solveset, FiniteSet
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import FUN16 as S
from common_checks import structure
x, y = symbols("x y", real=True)

def inverse(f):
    """swap x and y, solve for y"""
    return solve(Eq(x, f.subs(x, y)), y)

# idea: f(x)=2x+1, f(3)=7, f^-1(7)=3; mistake 1 inverse (x-1)/2
f = 2*x + 1
assert f.subs(x, 3) == 7 and inverse(f) == [(x - 1)/2] and ((x - 1)/2).subs(x, 7) == 3
assert simplify(1/f - (x - 1)/2) != 0
# one-to-one cards: y=4 cuts x^2 at +-2
assert set(solve(x**2 - 4, x)) == {-2, 2}
assert inverse(x**2) == [-sqrt(x), sqrt(x)] or set(inverse(x**2)) == {-sqrt(x), sqrt(x)}
# example 1
f1 = 3*x - 6
inv1 = (x + 6)/3
assert inverse(f1) == [inv1] and f1.subs(x, 2) == 0 and inv1.subs(x, 0) == 2 and R(6, 3) == 2
assert solve(Eq(f1, x), x) == [3] and inv1.subs(x, 3) == 3
# example 2: sqrt(x+4), x>=-4, range y>=0; inverse x^2-4, x>=0
f2 = sqrt(x + 4)
assert set(solve(Eq(x**2, y + 4), y)) == {x**2 - 4}
g2 = x**2 - 4
for t in [0, 1, 2, R(7, 3), 5]:
    assert simplify(f2.subs(x, g2.subs(x, t)) - t) == 0       # f(f^-1(t)) = t on x>=0
assert simplify(f2.subs(x, g2.subs(x, -1)) - (-1)) != 0      # fails for negative x -> domain needed
assert f2.subs(x, -4) == 0 and g2.subs(x, 0) == -4           # endpoints (-4,0) and (0,-4)
# hook / back to hook
fh = (x - 2)**2 + 1
assert solve(fh.diff(x), x) == [2] and fh.subs(x, 2) == 1      # turning point (2,1)
assert fh.subs(x, 1) == fh.subs(x, 3)                         # fails HLT on R
cands = solve(Eq(x, fh.subs(x, y)), y)
assert set(cands) == {2 - sqrt(x - 1), 2 + sqrt(x - 1)}
invh = 2 + sqrt(x - 1)
for t in [1, 2, 5, 10]:
    assert simplify(invh.subs(x, fh.subs(x, t + 2)) - (t + 2)) == 0   # undoes f on x>=2
assert expand((invh - 2)**2) == x - 1
assert invh.subs(x, 1) == 2                                     # range of inverse y>=2, domain x>=1
# exam: f=(3x+1)/(x-2)
fe = (3*x + 1)/(x - 2)
inve = (2*x + 1)/(x - 3)
assert inverse(fe) == [inve]
assert expand(x*(y - 2)) == x*y - 2*x
assert simplify(fe - (3 + 7/(x - 2))) == 0 and solve(Eq(fe, 3), x) == []
assert fe.subs(x, 3) == 10 and inve.subs(x, 10) == 3 and R(21, 7) == 3
assert simplify(fe.subs(x, inve) - x) == 0
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("FUN16 check: all values and anchors OK")
