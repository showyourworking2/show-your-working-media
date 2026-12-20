"""MEA07: recompute with sympy; check anchors/packaging."""
import sys, os
from sympy import Rational as R
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import MEA07 as S
from common_checks import structure
D = lambda s: R(s)  # exact decimals
# hook / back to hook: 1:100, 4.5 cm x 3.2 cm, $65/m2
L, W = D("4.5") * 100 / 100, D("3.2") * 100 / 100   # cm -> cm real -> m
assert (L, W) == (D("4.5"), D("3.2")) and L * W == D("14.4") and D("14.4") * 65 == 936
# wrong way in hook / mistake 1: off by factor 100
wrong = D("4.5") * D("3.2") * 100 / 10000; assert wrong == D("0.144") and (L * W) / wrong == 100
assert D("14.4") * 100**2 == 144000 and R(144000, 10000) == D("14.4")
# idea: 1 cm = 2 km
assert 2 * 100000 == 200000
# example 1
d = D("6.4") * 25000; assert d == 160000 and d / 100 == 1600 and d / 100 / 1000 == D("1.6")
assert d / 1000 == 160 and d / 100000 == D("1.6")  # mistake 2
# example 2
assert 12 * 100 == 1200 and R(1200, 8) == 150 and R(90, 150) == D("0.6")
# plan: 4500 mm = 4.5 m
assert R(4500, 1000) == D("4.5")
# example 3: 1:200 deck, 0.6 m tiles, +10%
a, b = 3 * 200 / R(100), D("2.4") * 200 / 100
assert 3 * 200 == 600 and D("2.4") * 200 == 480 and (a, b) == (6, D("4.8"))
A = a * b; assert A == D("28.8") and D("0.6")**2 == D("0.36") and A / D("0.36") == 80 and 80 * D("1.1") == 88
# exam: 1:50 000 park 3.6 x 2.5 cm
x, y = D("3.6") * 50000, D("2.5") * 50000
assert (x, y) == (180000, 125000) and (x / 100000, y / 100000) == (D("1.8"), D("1.25"))
assert D("1.8") + D("1.25") == D("3.05") and 2 * D("3.05") == D("6.1")
assert 1800 * 1250 == 2250000 and R(2250000, 10000) == 225
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("MEA07 check: all values and anchors OK")
