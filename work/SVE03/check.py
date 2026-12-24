import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import SVE03 as S
d=lambda a,b:a[0]*b[0]+a[1]*b[1]
assert d((3,4),(8,-6))==0 and d((2,1),(1,3))==5 and math.isclose(5/math.sqrt(50),math.cos(math.radians(45))) and d((4,2),(3,-6))==0 and d((4,-3),(1,7))==-17 and round(math.degrees(math.acos(-17/(5*math.sqrt(50)))),1)==118.7 and 4*6-(-3)*(-8)==0
structure(S); print("SVE03 check: OK")
