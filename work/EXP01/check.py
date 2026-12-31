import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import EXP01 as S
R = Rational; z = lambda e: simplify(e) == 0
x, u, t = symbols("x u t", real=True)
f = 3*2**x-6; assert f.subs(x, 0) == -3 and f.subs(x, 1) == 0 and limit(f, x, -oo) == -6
g = 4-2**(x+1); assert g.subs(x, 0) == 2 and g.subs(x, 1) == 0 and limit(g, x, -oo) == 4
h = 3*2**x+1; assert h.subs(x, 0) == 4 and h.subs(x, 2) == 13 and limit(h, x, -oo) == 1
T = lambda n: 0.1*2**n; assert abs(T(10)/10-10.24) < 1e-9 and round(T(20)/1000) == 105 and round(T(42)/1e6, -4) == 440000 and T(41)/1e6 < 384400 < T(42)/1e6
k = 9*R(1, 3)**x-1; assert k.subs(x, 0) == 8 and k.subs(x, 2) == 0 and limit(k, x, oo) == -1 and z(k+1-R(1, 3)**(x-2)) and k.subs(x, 1) > 0 > k.subs(x, 3)
assert 3*2**2 == 12 and 6**2 == 36
structure(S); print("EXP01 check: OK")
