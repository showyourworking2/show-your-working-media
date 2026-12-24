import sys, os, math, cmath
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import SCX04 as S
c=lambda a,b:cmath.isclose(a,b,abs_tol=1e-9)
assert c((1+1j)**8,16) and c((1-1j)**6,8j)
structure(S); print("SCX04 check: OK")
