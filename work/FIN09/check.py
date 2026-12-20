"""FIN09: recompute with sympy; check anchors/packaging."""
import sys, os
from sympy import Rational as R, Float, nsolve, symbols, log, ceiling
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import FIN09 as S
from common_checks import structure
cents = lambda x: R(round(float(x) * 100), 100)
# hook / EAR
ear = (1 + R(6, 100) / 12) ** 12 - 1
assert R(6, 100) / 12 == R(5, 1000) and round(float(ear), 4) == 0.0617 and round(float(ear) * 100, 2) == 6.17 and ear > R(61, 1000)
# interest on interest
assert 1000 * R(105, 100) == 1050 and 1050 * R(105, 100) == R(110250, 100) and R(110250, 100) - 1050 == R(5250, 100)
assert cents(1000 * R(105, 100) ** 10) == R(162889, 100) and round(float(1000 * R(105, 100) ** 10)) == 1629
assert cents(R(45, 10) * R(103, 100) ** 10) == R(605, 100)
# periods
assert 5 * 12 == 60
# example 1
assert R(48, 1000) / 12 == R(4, 1000)
A1 = 8000 * R(1004, 1000) ** 60
assert cents(A1) == R(1016513, 100) and cents(A1 - 8000) == R(216513, 100)
# example 2
assert R(36, 1000) / 4 == R(9, 1000) and 4 * 4 == 16
P2 = 20000 / R(1009, 1000) ** 16
assert cents(P2) == R(1732891, 100)
# mistakes
assert float(8000 * R(1048, 1000) ** 60) > 130000 and float(8000 * R(1048, 1000) ** 60) < 140000
assert R(1016513, 100) - 8000 == R(216513, 100)
# exam
assert cents(5000 * R(107, 100) ** 6) == R(750365, 100) and cents(5000 * R(107, 100) ** 7) == R(802891, 100)
assert 5000 * R(107, 100) ** 6 < 8000 < 5000 * R(107, 100) ** 7
n = log(R(8, 5)) / log(R(107, 100)); assert round(float(n), 2) == 6.95 and ceiling(n) == 7
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("FIN09 check: all values and anchors OK")
