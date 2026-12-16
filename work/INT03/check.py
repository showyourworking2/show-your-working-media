"""INT03: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import symbols, integrate, Rational as R, log, N
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import INT03 as S
from common_checks import structure
x = symbols("x")
def sums(f, a, b, n):
    h = R(b - a, n); xs = [a + i*h for i in range(n + 1)]; ys = [f(v) for v in xs]
    return h, ys, h*sum(ys[:-1]), h*sum(ys[1:])
# hook
h, ys, L, Rr = sums(lambda v: v**2, 0, 2, 4)
assert h == R(1, 2) and L == R(7, 4) and Rr == R(15, 4) and ys[1:] == [R(1,4), 1, R(9,4), 4]
assert integrate(x**2, (x, 0, 2)) == R(8, 3) and L < R(8, 3) < Rr
# ex1
h, ys, L, Rr = sums(lambda v: v**2 + 1, 0, 2, 4)
assert ys == [1, R(5,4), 2, R(13,4), 5] and L == R(15, 4) and Rr == R(23, 4) and sum(ys[:-1]) == R(15, 2) and sum(ys[1:]) == R(23, 2)
assert L < integrate(x**2 + 1, (x, 0, 2)) < Rr
# ex2
h, ys, L, Rr = sums(lambda v: 1/v, 1, 3, 4)
assert ys == [1, R(2,3), R(1,2), R(2,5), R(1,3)] and abs(N(L) - 1.2833) < 1e-3 and abs(N(sum(ys[:-1])) - 2.5667) < 1e-3
assert Rr == R(19, 20) and sum(ys[1:]) == R(19, 10) and Rr < log(3) < L
# exam
h, ys, L, Rr = sums(lambda v: v**3, 1, 3, 4)
assert ys == [1, R(27,8), 8, R(125,8), 27] and L == 14 and Rr == 27 and sum(ys[:-1]) == 28 and sum(ys[1:]) == 54 and (L + Rr)/2 == R(41, 2)
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
assert S.YT["title"].startswith("Estimating")
print("INT03 check: all values and anchors OK")
