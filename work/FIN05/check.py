"""FIN05: recompute every value shown or spoken; check anchors/packaging."""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import FIN05 as S
from common_checks import structure
from sympy import Rational as R, N
def cents(x): return round(float(N(x, 20)) * 100) / 100
# hook / back to hook
total = 120 + 50 * 24; assert 50 * 24 == 1200 and total == 1320 and total - 1200 == 120
borrowed = 1200 - 120; assert borrowed == 1080
r = R(120) / (borrowed * R(24, 52)); assert abs(float(r) - 0.241) < 0.0005 and round(float(r) * 100, 1) == 24.1
assert R(120, 1200) == R(1, 10)  # mistake 2 wrong answer: 10%
# example 1
dep = R(10, 100) * 2400; assert dep == 240 and 24 * 110 == 2640 and 240 + 2640 == 2880 and 2880 - 2400 == 480
# example 2
assert R(360, 4) == 90 and 2 * 10 == 20 and 360 + 20 == 380 and round(20 / 360 * 100, 1) == 5.6
# example 3
A = 1500 * (1 + R(2, 10) / 365) ** 30
assert cents(A) == 1524.85 and cents(A - 1500) == 24.85
# exam
Aa = 900 * (1 + R(18, 100) / 365) ** 60; assert cents(Aa) == 927.02
B = 90 + 40 * 24; assert 40 * 24 == 960 and B == 1050 and B - 900 == 150
C = 4 * 225 + 10; assert 4 * 225 == 900 and C == 910
assert min(cents(Aa), B, C) == C and cents(Aa) < B
structure(S); print("FIN05 check: all values and anchors OK")
