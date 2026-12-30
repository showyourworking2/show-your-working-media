import sys, os, math, cmath
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import SCX03 as S
pi=math.pi; R=math.sqrt
cis=lambda r,t:r*cmath.exp(1j*t); eq=lambda a,b:abs(a-b)<1e-9
assert eq((1+R(3)*1j)*(R(3)+1j),4j) and eq(cis(2,pi/3),1+R(3)*1j) and eq(cis(R(2),3*pi/4),-1+1j)
assert eq(cis(4,pi/6),2*R(3)+2j) and eq(cis(2,pi/3)*cis(3,pi/6),6j) and eq(cis(2,pi/6),R(3)+1j)
assert eq((R(3)+1j)*(1+1j),cis(2*R(2),5*pi/12))
structure(S); print("SCX03 check: OK")
