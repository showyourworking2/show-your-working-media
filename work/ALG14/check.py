"""ALG14: speed, stopping distance, BAC and dosage values; anchors/packaging."""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import ALG14 as S
from common_checks import structure
from sympy import Rational as R
ms = lambda v: R(v) / R("3.6")
assert R(210) / R("2.5") == 84 and ms(72) == 20 and ms(90) == 25
r, b = ms(72) * R("1.5"), R(72**2, 170)
assert r == 30 and round(float(b), 1) == 30.5 and round(float(r + b), 1) == 60.5 and 0.45 < float(r / (r + b)) < 0.55
assert 72 * R("1.5") == 108
top, bot = 10*4 - R("7.5")*3, R("6.8")*80
assert top == R("17.5") and bot == 544 and round(float(top/bot), 3) == 0.032 and round(0.032/0.015, 1) == 2.1 == round(float(top/bot)/0.015, 1)
assert R(8*600, 8+12) == 240
r2, b2 = 25*2, R(90**2, 170)
assert r2 == 50 and round(float(b2), 1) == 47.6 and round(float(r2+b2), 1) == 97.6 and round(float(r2+b2) - 90, 1) == 7.6
structure(S); print("ALG14 check: all values and anchors OK")
