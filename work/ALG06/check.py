"""ALG06: recompute every value shown or spoken; check anchors/packaging."""
import sys, os
from sympy import symbols, solve, expand, Rational as R, Eq
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import ALG06 as S
from common_checks import structure
x, y, a, c, m = symbols("x y a c m")

# idea
assert all(p + q == 5 for p, q in [(1, 4), (2, 3), (3, 2)])
assert solve([Eq(y, x + 1), Eq(y, -x + 5)], [x, y]) == {x: 2, y: 3} and 2 + 1 == 3 and -2 + 5 == 3
assert solve([Eq(y, x + 1), Eq(y, x + 3)], [x, y]) == []          # parallel: none
# example 1 substitution
assert expand(3*x + 2*(2*x - 3)) == 7*x - 6 and solve(7*x - 6 - 22, x) == [4] and 28 / 7 == 4
assert 2*4 - 3 == 5 and 3*4 + 2*5 == 12 + 10 == 22
assert solve([Eq(y, 2*x - 3), Eq(3*x + 2*y, 22)], [x, y]) == {x: 4, y: 5}
# example 2 elimination
assert expand((2*x + 3*y) + (5*x - 3*y)) == 7*x and 13 + 22 == 35
assert solve([Eq(2*x + 3*y, 13), Eq(5*x - 3*y, 22)], [x, y]) == {x: 5, y: 1}
assert 2*5 + 3*1 == 13 and 5*5 - 3*1 == 25 - 3 == 22
# tickets
assert 2*64 == 128 and 3*72 == 216
assert expand(3*(2*a + 5*c) - 2*(3*a + 2*c)) == 11*c and 216 - 128 == 88 and 88 / 11 == 8
assert 2*8 == 16 and 3*16 + 2*8 == 64 and 120 - 74 == 46 and 64 - 16 == 48 and 48 / 3 == 16
assert solve([Eq(3*a + 2*c, 64), Eq(2*a + 5*c, 72)], [a, c]) == {a: 16, c: 8}
assert 2*16 + 5*8 == 32 + 40 == 72
# mistakes
assert expand(2*(2*x - 3)) == 4*x - 6
# exam
sol = solve([Eq(c + m, 120), Eq(R(9, 2)*c + R(7, 2)*m, 494)], [c, m])
assert sol == {c: 74, m: 46}
assert expand(R(9, 2)*c + R(7, 2)*(120 - c)) == c + 420 and R(7, 2)*120 == 420
assert R(9, 2)*74 == 333 and R(7, 2)*46 == 161 and 333 + 161 == 494
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("ALG06 check: all values and anchors OK")
