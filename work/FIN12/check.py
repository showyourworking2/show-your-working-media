"""FIN12: recompute every value shown or spoken; check anchors/packaging."""
import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import FIN12 as S
from common_checks import structure
from sympy import Rational as R

def sched(v, r, pay, n):
    out = []
    for _ in range(n):
        i = v * r; v = v + i - pay; out.append((i, pay - i, v))
    return out
A = sched(R(10000), R(1, 100), 500, 3)
money = lambda s: R(s.replace("$", "").replace(",", ""))
for row, (i, p, v) in zip([S.R1, S.R2, S.R3], A):
    assert [money(row[2]), money(row[3]), money(row[4])] == [i, p, v], row
assert sched(R(10000), R(2, 100), 500, 1)[0][1] == 300 and sched(R(10000), R(1, 100), 600, 1)[0][1] == 500
B = sched(R(6000), R(15, 1000), 400, 2)
assert [b[2] for b in B] == [5690, R("5375.35")] and [b[0] for b in B] == [90, R("85.35")]
assert B[0][0] + B[1][0] == R("175.35") and 5690 * R("1.015") == R("5775.35") and R(18, 12) == R("1.5")
structure(S); print("FIN12 check: all values and anchors OK")
