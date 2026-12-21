"""ALG02: recompute with sympy; check anchors/packaging."""
import sys, os
from sympy import Rational as R, symbols, solve, Eq
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import ALG02 as S
from common_checks import structure
x, h, w = symbols("x h w")
# hook / back to hook
assert solve(Eq(80 + 55 * h, 300), h) == [4] and 55 * 4 + 80 == 300 and 55 * 4 == 220 and 300 - 80 == 220
assert abs(R(300, 55) - R("5.45")) < R("0.005")  # 5.4545...
# idea
assert solve(Eq(3 * x + 5, 23), x) == [6] and 23 - 5 == 18 and 3 * 6 + 5 == 23
# example 1
assert solve(Eq(3 * (x - 4), 2 * x + 5), x) == [17] and 3 * 13 == 39 and 2 * 17 + 5 == 39 and 17 - 4 == 13
# example 2
assert solve(Eq((2 * x + 1) / 3, (x + 4) / 2), x) == [10] and R(21, 3) == 7 and R(14, 2) == 7
assert 2 * 10 + 1 == 21 and 10 + 4 == 14 and 4 * 10 + 2 == 3 * 10 + 12 == 42
# example 3
assert solve(Eq(120 + 40 * w, 210 + 25 * w), w) == [6] and 120 + 40 * 6 == 360 == 210 + 25 * 6 and 210 - 120 == 90 and 40 - 25 == 15 and 15 * 6 == 90
# mistake 1
assert solve(Eq(2 * (x + 5), 18), x) == [4] and solve(Eq(2 * x + 5, 18), x) == [R(13, 2)] and 18 - 10 == 8
# mistake 2
assert solve(Eq(5 * x - 3, 2 * x + 9), x) == [4] and 3 * 4 == 12 and R(9 - 3, 3) == 2
# exam
assert solve(Eq(45 + 18 * h, 30 + 23 * h), h) == [3] and 45 - 30 == 15 and 23 - 18 == 5 and 45 + 18 * 3 == 99 == 30 + 23 * 3
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("ALG02 check: all values and anchors OK")
