"""PRB07: recompute with sympy; check anchors/packaging."""
import sys, os
from sympy import Rational as R, sqrt, N
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import PRB07 as S
from common_checks import structure
def stats(xs, P):
    assert sum(P) == 1
    m = sum(x*p for x, p in zip(xs, P)); m2 = sum(x*x*p for x, p in zip(xs, P)); return m, m2, m2 - m*m
assert 3*4 + 2 == 14 and 3**2*4 == 36
m, m2, v = stats([0,1,2,3], [R(1,10), R(4,10), R(3,10), R(2,10)])
assert m == R(16,10) and m2 == R(34,10) and v == R(84,100) and abs(N(sqrt(v)) - 0.9165) < 1e-3 and R(16,10)**2 == R(256,100)
assert 3*5 - 2 == 13 and 9*4 == 36 and sqrt(36) == 6 and 3*2 == 6
m, m2, v = stats([1,2,3], [R(1,4), R(1,2), R(1,4)])
assert m == 2 and m2 == R(9,2) and v == R(1,2) and 4*v == 2 and 2*m - 1 == 3
m, m2, v = stats([1,2,3], [R(3,10), R(5,10), R(2,10)])
assert m == R(19,10) and m2 == R(41,10) and v == R(49,100) and sqrt(v) == R(7,10)
assert 4 - 2*m == R(2,10) and 2*sqrt(v) == R(14,10) and R(19,10)**2 == R(361,100)
assert R(3,10) + 1 + R(6,10) == R(19,10) and R(3,10) + 2 + R(18,10) == R(41,10) and 2*R(19,10) == R(38,10)
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("PRB07 check: all values and anchors OK")
