import sys, os, math, cmath
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import SVE08 as S
def cr(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
assert cr((1,2,3),(4,5,6))==(-3,6,-3) and dot((1,2,3),(-3,6,-3))==0 and cr((3,0,0),(1,4,0))==(0,0,12) and cr((1,0,0),(0,1,0))==(0,0,1)
assert cr((-1,2,0),(-1,0,3))==(6,3,2) and math.hypot(6,3,2)==7
structure(S); print("SVE08 check: OK")
