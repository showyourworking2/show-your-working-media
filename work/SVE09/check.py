import sys, os, math, cmath
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import SVE09 as S
def cr(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
assert round(math.degrees(math.acos(20/21)),1)==17.8 and dot((1,2,2),(2,3,6))==20
assert (2+1,0+1,1)==(1+2,1,3-2)==(3,1,1)
structure(S); print("SVE09 check: OK")
