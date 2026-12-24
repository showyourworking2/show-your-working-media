import sys, os, math, cmath
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import SCX05 as S
c=cmath.isclose
r3=3**.5
assert all(c(z**3,8) for z in (2,complex(-1,r3),complex(-1,-r3))) and all(c(z**2,4j,abs_tol=1e-9) for z in (complex(2**.5,2**.5),-complex(2**.5,2**.5))) and all(c(z**3,-27) for z in (-3,complex(1.5,1.5*r3),complex(1.5,-1.5*r3)))
structure(S); print("SCX05 check: OK")
