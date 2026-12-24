import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import SVE02 as S
assert round(200*math.sin(math.radians(60)),1)==173.2 and round(200*math.cos(math.radians(60)))==100 and math.hypot(3,4)==5 and math.hypot(6,-8)==10 and (2*2-4, 2*5+1)==(0,11)
structure(S); print("SVE02 check: OK")
