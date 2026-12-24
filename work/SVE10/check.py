import sys, os, math, cmath
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import SVE10 as S
def cr(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
n=(2,1,2); assert dot(n,(1,2,3))==10 and dot(n,(2,2,2))==10 and math.hypot(*n)==3
assert all(t+2+4-t==6 and t-2+4-t==2 for t in range(-3,4)) and abs(dot((2,-2,1),(3,1,2))-3)/3==1
structure(S); print("SVE10 check: OK")
