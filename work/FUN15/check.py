"""FUN15: recompute every value shown or spoken; check anchors/packaging."""
import sys, os
from sympy import symbols, sqrt, Rational as R, expand, simplify, solve, Eq
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import FUN15 as S
from common_checks import structure
x, y, X, Y = symbols("x y X Y", real=True)

def rule(f, mx, my):
    """Image of y = f(x) under (x, y) -> (mx, my): solve for x, y in terms of X, Y, substitute, solve for Y."""
    s = solve([Eq(X, mx), Eq(Y, my)], [x, y], dict=True)[0]
    return solve(Eq(s[y], f.subs(x, s[x])), Y)

# hook / back to hook: up 3 then x2 from x-axis
assert [expand(e) for e in rule(x**2, x, 2 * (y + 3))] == [2 * X**2 + 6]
assert [expand(e) for e in rule(x**2, x, 2 * y + 3)] == [2 * X**2 + 3]       # stretch first, then up 3
assert expand(2 * (y + 3)) == 2 * y + 6
# translations / dilations / reflections
assert solve(x - 2, x) == [2]
assert simplify(sqrt((x * 2) / 2) - sqrt(x)) == 0                            # (x,y)->(2x,y) on y=sqrt(x/2) form
assert rule(sqrt(x), 2 * x, y) == [sqrt(X / 2)] or simplify(rule(sqrt(x), 2 * x, y)[0] - sqrt(X / 2)) == 0
assert rule(sqrt(x), x, 2 * y) == [2 * sqrt(X)]
assert rule(sqrt(x), x, -y) == [-sqrt(X)] and simplify(rule(sqrt(x), -x, y)[0] - sqrt(-X)) == 0
# mapping example: x3 from x-axis, 2 left, 1 down
assert [expand(e) for e in rule(x**2, x - 2, 3 * y - 1)] == [expand(3 * (X + 2)**2 - 1)]
# example 1: reflect in y-axis then 4 right
r1 = rule(sqrt(x), -x + 4, y)[0]
assert simplify(r1 - sqrt(4 - X)) == 0 and r1.subs(X, 3) == 1 and r1.subs(X, 4) == 0
assert (-1 + 4, 1) == (3, 1) and (-0 + 4, 0) == (4, 0)
# example 2: y = -2(x+1)^2 + 5
r2 = rule(x**2, x - 1, -2 * y + 5)[0]
assert expand(r2 - (-2 * (X + 1)**2 + 5)) == 0
assert (0 - 1, -2 * 0 + 5) == (-1, 5) and (-2 * (0 + 1)**2 + 5) == 3
# mistakes
assert simplify(rule(sqrt(x), x / 2 + 3, y)[0] - sqrt(2 * (X - 3))) == 0 and expand(2 * (X - 3)) == 2 * X - 6
assert simplify(rule(sqrt(x), x / 2, y)[0] - sqrt(2 * X)) == 0
# exam
r3 = rule(sqrt(x), x / 3 + 2, y - 4)[0]
assert simplify(r3 - (sqrt(3 * X - 6) - 4)) == 0
assert (R(9, 3) + 2, 3 - 4) == (5, -1) and r3.subs(X, 5) == -1 and sqrt(15 - 6) == 3
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("FUN15 check: all values and anchors OK")
