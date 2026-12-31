import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import SCA11 as S
R = Rational
x, y, r, h, t = symbols("x y r h t", positive=True)
v = symbols("v", real=True); ok = lambda f, g: simplify(diff(f, v)-g(f)) == 0
assert ok(3*exp(2*v), lambda f: 2*f) and not ok(exp(2*v)+2, lambda f: 2*f) and round(3*math.e**2, 1) == 22.2 and round(math.e**2+2, 1) == 9.4
g = 2*v**3-4*v+5; assert diff(g, v) == 6*v**2-4 and g.subs(v, 1) == 3
g = 1/(2-v); assert ok(g, lambda f: f**2) and g.subs(v, 0) == R(1, 2)
g = -sqrt(v**2+9); assert ok(g, lambda f: v/f) and g.subs(v, 0) == -3
g = v**2+2/v; assert simplify(v*diff(g, v)+g-3*v**2) == 0
g = 1+3*exp(v**2); assert ok(g, lambda f: 2*v*(f-1)) and g.subs(v, 0) == 4 and round(1+3*math.e, 2) == 9.15
structure(S); print("SCA11 check: OK")
