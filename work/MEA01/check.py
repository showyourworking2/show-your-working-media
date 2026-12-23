"""MEA01: recompute every value shown or spoken; check anchors/packaging."""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import MEA01 as S
from common_checks import structure
from sympy import Rational as R, Float, N, floor, log
def sf(x, n):  # round to n significant figures, exact
    x = R(x); e = int(floor(log(abs(x), 10))); q = R(10) ** (e - n + 1)
    return R(int(x / q + R(1, 2))) * q
# hook / back to hook
V = R(2) * R(3, 2) * R(8, 10); assert V == R(24, 10) and V * 1000 == 2400
# rules
assert 100**2 == 10000 and 100**3 == 10**6 and 100**3 // 1000 == 1000  # 1 m^3 = 10^6 mL = 1000 L
# example 1
assert R(35, 10) * 1000 * 100 == 350000 and R(45000, 10000) == R(45, 10) and R(750, 1000) == R(75, 100)
# example 2
assert R(35, 10) * 10**5 == 350000 and R(42, 10) * R(1, 10**4) == R(42, 100000)  # 0.000 42
assert R(35, 10) * 4 == 14 and 5 + (-3) == 2 and R(35, 10) * 10**5 * 4 * R(1, 10**3) == 1400 == R(14, 10) * 10**3
# example 3
assert sf(R(4562, 10**6), 2) == R(46, 10**4) and sf(34780, 3) == 34800
assert R(1, 2) * 1 == R(1, 2)  # mm
assert R(124, 10) - R(5, 100) == R(1235, 100) and R(124, 10) + R(5, 100) == R(1245, 100)
pe = R(5, 100) / R(124, 10) * 100; assert round(float(pe), 2) == 0.40
# mistakes
assert sf(34780, 3) != 348
# exam
Vp = 25 * 10 * R(18, 10); assert Vp == 450 and Vp * 1000 == 450000 == R(45, 10) * 10**5
m = R(450000, 350); assert round(float(m), 1) == 1285.7
h = m / 60; assert round(float(h), 2) == 21.43 and sf(h, 2) == 21
structure(S); print("MEA01 check: all values and anchors OK")
