import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import EXP05 as S
R = Rational; z = lambda e: simplify(e) == 0
x, u, t = symbols("x u t", real=True)
L2 = lambda e: log(e, 2)
f = L2(x+4)-1; assert z(f.subs(x, -2)) and z(f.subs(x, 0)-1); g = L2(4-x); assert z(g.subs(x, 3)) and z(g.subs(x, 0)-2)
F = lambda v: 2**(v-1)+3; G = lambda v: math.log2(v-3)+1; assert all(abs(G(F(v))-v) < 1e-9 for v in (-3, 0, 2.5, 7))
assert 2**20 == 1048576 and round(2**20/1e5, 1) == 10.5
h = 2*L2(x+2)+3; assert z(h.subs(x, -1)-3) and z(h.subs(x, 2)-7) and z(h.subs(x, 0)-5) and z(h.subs(x, 2**R(-3, 2)-2)) and round(2**-1.5-2, 2) == -1.65
assert math.log2(8) == 3 and math.log2(4)+math.log2(4) == 4
structure(S); print("EXP05 check: OK")
