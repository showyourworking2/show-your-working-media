import sys, os, math, cmath
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import STR03 as S
pi=math.pi; sec=lambda x:1/math.cos(x)
assert all(abs(sec(x)-2)<1e-9 for x in (pi/3,5*pi/3))
assert all(abs(math.tan(x)**2+sec(x)-1)<1e-9 for x in (0,2*pi/3,4*pi/3,2*pi))
import sympy as sp
c=sp.symbols('c'); assert sorted(sp.solve((1/c)**2+(1/c)-2,c))==[sp.Rational(-1,2),1]
for x in (0.3,1.1,2.4): assert abs(math.tan(x)**2+1-sec(x)**2)<1e-9 and abs(1+(1/math.tan(x))**2-(1/math.sin(x))**2)<1e-9
structure(S); print("STR03 check: OK")
