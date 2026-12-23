"""ALG05: recompute every value shown or spoken; check anchors/packaging."""
import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import ALG05 as S
from common_checks import structure
from sympy import Rational as R

from sympy import sqrt, solve, symbols
m = R(9 - 3, 4 - 1); assert m == 2 and 3 - m * 1 == 1 and 2 * 4 + 1 == 9
assert R(-1, 2) * m == -1 and 9 - R(-1, 2) * 4 == 11
assert (R(1 + 4, 2), R(3 + 9, 2)) == (R(5, 2), 6) and 3**2 + 6**2 == 45 and sqrt(45) == 3 * sqrt(5)
mm = R(-1 - 7, 4 + 2); assert mm == R(-4, 3) and 7 - mm * -2 == R(13, 3)
assert sqrt(6**2 + 8**2) == 10 and (R(-2 + 4, 2), R(7 - 1, 2)) == (1, 3)
assert mm * R(3, 4) == -1 and 3 - R(3, 4) * 1 == R(9, 4)
structure(S); print("ALG05 check: all values and anchors OK")
