import sys, os, math, cmath
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import SVE11 as S
assert (1+2+3,2+2-3,1-2+6)==(6,1,5)
from fractions import Fraction
def det(M): a,b,c=M; return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
assert det([(1,1,1),(2,1,-1),(1,-1,2)])!=0
assert det([(1,1,1),(1,-1,1),(2,0,2)])==0
assert det([(1,2,1),(1,3,2),(2,5,3)])==0 and det([(1,2,1),(1,3,2),(2,5,4)])!=0
for z in (0,1,5):
    y=2-z; x=4-2*y-z
    assert x+3*y+2*z==6 and 2*x+5*y+3*z==10
structure(S); print("SVE11 check: OK")
