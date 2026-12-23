"""FIN16: recompute every value shown or spoken; check anchors/packaging."""
import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import FIN16 as S
from common_checks import structure
from sympy import Rational as R

assert R(6, 12) == R(1, 2) and R(5, 1000) * 20000 == 100 and 100 * 60 == 6000
def step(v, r, pay): return v * r, pay - v * r, v + v * r - pay
a = step(R(20000), R(5, 1000), 300); b = step(a[2], R(5, 1000), 300)
assert a == (100, 200, 19800) and b == (99, 201, 19599)
assert step(R(20000), R(5, 1000), 400)[1] == 300
assert R(9, 12) == R(3, 4) and R(75, 10000) * 20000 == 150
assert R(48, 10) / 12 == R(4, 10) and R(4, 1000) * 50000 == 200 and 36 * 200 == 7200
assert R(54, 10) / 12 == R(45, 100) and R(45, 10000) * 50000 == 225
structure(S); print("FIN16 check: all values and anchors OK")
