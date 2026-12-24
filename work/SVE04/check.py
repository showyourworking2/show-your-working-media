import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import SVE04 as S
d=lambda a,b:a[0]*b[0]+a[1]*b[1]
assert round(100*math.cos(math.radians(30)),1)==86.6 and d((2,4),(3,1))==10==d((3,1),(3,1)) and d((-1,3),(3,1))==0 and round(math.sqrt(10),2)==3.16 and d((5,5),(3,4))/5==7 and math.isclose(d((.8,-.6),(3,4)),0,abs_tol=1e-9)
structure(S); print("SVE04 check: OK")
