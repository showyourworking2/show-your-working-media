"""STA02: recompute every value shown or spoken; check anchors/packaging."""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import STA02 as S
from common_checks import structure
from sympy import Rational as R
# hook / back to hook
assert 720 + 480 == 1200
assert R(480, 1200) == R(2, 5) and R(2, 5) * 50 == 20 and R(720, 1200) * 50 == 30 and 20 + 30 == 50
assert R(480, 1200) * 100 == 40 and 50 / 2 == 25 and R(480, 1200) * 50 != 25
# example 1 systematic
k = R(600, 40); assert k == 15 and 1 <= 7 <= 15
seq = [7 + 15 * i for i in range(40)]
assert seq[:4] == [7, 22, 37, 52] and seq[-1] == 7 + 39 * 15 == 592 and len(seq) == 40 and seq[-1] <= 600
# example 2 stratified
assert 210 + 154 + 86 == 450
a, b, c = R(210, 450) * 30, R(154, 450) * 30, R(86, 450) * 30
assert a == 14 and round(float(b), 2) == 10.27 and round(float(c), 2) == 5.73
assert round(b) == 10 and round(c) == 6 and 14 + 10 + 6 == 30 and a + b + c == 30
# mistakes
assert round(float(R(40, 600)), 2) == 0.07
# exam
g = [1600, 2800, 2400, 1200]; assert sum(g) == 8000 and R(8000, 200) == 40
alloc = [R(x, 8000) * 200 for x in g]; assert alloc == [x / R(40) for x in g] == [40, 70, 60, 30] and sum(alloc) == 200
structure(S); print("STA02 check: all values and anchors OK")
