import sys, os, math, cmath
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import SCX07 as S
assert (2j)**2+4==0 and (2+3j)**2-4*(2+3j)+13==0 and 1-5+9-5==0 and (2+1j)**2-4*(2+1j)+5==0 and all(z**3-4*z**2+9*z-10==0 for z in (2,1+2j,1-2j)) and all(z**4==16 for z in (2,-2,2j,-2j))
structure(S); print("SCX07 check: OK")
