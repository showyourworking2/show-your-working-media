"""SEQ05: recompute every value shown or spoken; check anchors/packaging."""
import sys, os, statistics as st
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import SEQ05 as S
from common_checks import structure
from sympy import Rational as R, symbols, solve
u = symbols("u")
def step(x, r, d, n):
    out = []
    for _ in range(n): x = r*x + d; out.append(x)
    return out
assert step(200, R(8,10), 100, 3) == [260, 308, R(3464,10)]
assert solve(u - (R(8,10)*u + 100), u) == [500] and 500*R(2,10) == 100
assert step(10, 2, 1, 3) == [21, 43, 87]
assert step(50, R(6,10), 50, 2) == [80, 98]
assert solve(u - (R(6,10)*u + 50), u) == [125]
structure(S); print("SEQ05 check: all values and anchors OK")
assert step(1000, R(101,100), 200, 2) == [1210, R(14221,10)]
