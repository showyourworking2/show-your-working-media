import sys, os, math, cmath
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import SVE12 as S
v=lambda t:(2*t,4)
assert v(1.5)==(3,4) and math.hypot(*v(1.5))==5
h=1e-6
r=lambda t:(t*t+t,t**3+2)
for t in (0.3,2.0):
    d=[(a-b)/(2*h) for a,b in zip(r(t+h),r(t-h))]
    assert math.isclose(d[0],2*t+1,rel_tol=1e-5) and math.isclose(d[1],3*t*t,rel_tol=1e-5)
assert r(0)==(0,2)
assert math.hypot(2,2*2-4)==2 and all(math.hypot(2,2*t-4)>=2 for t in (0,1,3,5))
for t in (1,3): assert (2*t)**2/4-2*(2*t)==t*t-4*t
assert (3*3)==9 and (4*3)**2/16==9
structure(S); print("SVE12 check: OK")
