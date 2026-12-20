"""FIN18: recompute with sympy; check anchors/packaging."""
import sys, os
from sympy import Rational as R, ceiling, floor
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import FIN18 as S
from common_checks import structure
cents = lambda x: R(round(float(x) * 100), 100)
# hook / back to hook
assert R(15000, 100) == 150 and 150 * R(95, 10) == 1425 and 1425 * 2 == 2850
assert 150 * R(45, 10) == 675 and 675 * 2 == 1350 and 2850 - 1350 == 1500
assert 27000 - 24000 == 3000 and R(3000, 1500) == 2
# example 1
assert R(28750, 100) == R(2875, 10) and ceiling(R(28750, 100)) == 288 and 288 * 3 == 864
assert 28750 + 864 + 850 + 520 == 30984
# example 2
rate = R(486, 10) / 640 * 100; assert round(float(rate), 1) == 7.6 and float(rate) == 7.59375
assert R(420, 100) * R(76, 10) == R(3192, 100) and cents(R(3192, 100) * R(195, 100)) == R(6224, 100)
# example 3
assert R(12000, 100) == 120 and 120 * R(76, 10) == 912 and 912 * R(195, 100) == R(177840, 100)
assert 850 + 520 == 1370
tot = R(177840, 100) + 1240 + 1370 + 680 + 300; assert tot == R(536840, 100)
assert cents(tot / 52) == R(10324, 100) and round(float(tot / 12000) * 100) == 45 and round(float(tot / 52)) == 103
# mistakes
assert round(640 / 48.6, 1) == 13.2 and floor(R(2875, 10)) * 3 == 861
# exam
wk = R(23, 10) * R(68, 10); assert wk == R(1564, 100)
assert cents(wk * R(205, 100)) == R(3206, 100)
assert wk * R(205, 100) == R(32062, 1000)
fy = wk * R(205, 100) * 52; assert cents(fy) == R(166722, 100)
assert cents(fy + 1850) == R(351722, 100) and 230 * 52 == 11960
assert round(float((fy + 1850) / 11960) * 100) == 29
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("FIN18 check: all values and anchors OK")
