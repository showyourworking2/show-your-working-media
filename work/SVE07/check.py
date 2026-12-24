import sys, os, math, cmath
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import SVE07 as S
assert math.dist((0,0,0),(3,4,12))==13 and 2-2+4==4 and round(math.degrees(math.acos(4/9)),1)==63.6 and math.dist((2,-1,3),(8,2,1))==7
assert [3*(b-a) for a,b in zip((1,2,3),(3,5,4))]==[c-a for a,c in zip((1,2,3),(7,11,6))]
structure(S); print("SVE07 check: OK")
