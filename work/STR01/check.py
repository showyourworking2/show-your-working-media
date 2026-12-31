import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import STR01 as S
R = Rational; z = lambda e: simplify(e) == 0
x, t = symbols("x t", real=True)
A, B = symbols("A B", real=True)
assert expand_trig(sin(A+B)) - (sin(A)*cos(B)+cos(A)*sin(B)) == 0 and expand(expand_trig(cos(A+B)) - (cos(A)*cos(B)-sin(A)*sin(B))) == 0
num0 = lambda e: all(abs(N(e.subs({A: a, B: b, x: a}))) < 1e-9 for a, b in ((0.3, 0.5), (1.1, 0.2), (0.7, 2.6)))
assert num0(tan(A+B)-(tan(A)+tan(B))/(1-tan(A)*tan(B))) and num0(sin(2*A)-2*sin(A)*cos(A)) and num0(cos(2*A)-2*cos(A)**2+1) and num0(cos(2*A)-1+2*sin(A)**2) and num0(cos(2*A)-cos(A)**2+sin(A)**2) and num0(tan(2*A)-2*tan(A)/(1-tan(A)**2))
r = sqrt(3); assert z((1+1/r)/(1-1/r)-(r+1)/(r-1)) and z((r+1)/(r-1)-(2+r)) and expand((r+1)**2) == 4+2*r and z(tan(5*pi/12)-2-r)
assert R(4,5)**2+R(3,5)**2 == 1 == R(12,13)**2+R(5,13)**2 and R(4,5)*-R(5,13) == -R(20,65) and R(3,5)*R(12,13) == R(36,65) and R(-20+36,65) == R(16,65)
assert num0(sin(2*A)/(1+cos(2*A))-tan(A)) and 2*R(3,5)*R(4,5) == R(24,25) and 1-2*R(9,25) == R(7,25)
s = (1-sqrt(2)/2)/2; assert z(s-(2-sqrt(2))/4) and abs(N(sin(pi/8)-sqrt(2-sqrt(2))/2)) < 1e-12
assert solveset(sin(2*x)-cos(x), x, Interval(0, 2*pi)) == FiniteSet(pi/6, pi/2, 5*pi/6, 3*pi/2)
structure(S); print("STR01 check: OK")
