import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import SVE01 as S
assert math.hypot(3,4)==5 and round(math.degrees(math.atan(3/4)),1)==36.9 and round(20*math.sqrt(2),1)==28.3
assert math.hypot(12,5)==13 and round(math.degrees(math.atan(12/5)),1)==67.4 and round(67.4+180)==247
structure(S); print("SVE01 check: OK")
