import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import SPR04 as S
from fractions import Fraction as Fr
assert Fr(27,99)==Fr(3,11) and Fr(15,90)==Fr(1,6) and abs(3/11-0.272727272727)<1e-9
structure(S); print("SPR04 check: OK")
