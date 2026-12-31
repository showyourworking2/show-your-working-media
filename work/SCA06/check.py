import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import SCA06 as S
x = symbols("x", real=True); R = Rational
PTS = (R(17, 10), R(23, 10), R(29, 10))
def z(e, pts=PTS): return simplify(e) == 0 or all(abs(N(e.subs(x, p))) < 1e-12 for p in pts)
def anti(F, f, pts=PTS): return z(diff(F, x) - f, pts)
def quad(f, a, b, v): return abs(N(Integral(f, (x, a, b))) - N(v)) < 1e-9
assert not anti(x**2/2*sin(x), x*cos(x)) and anti(x*sin(x)+cos(x), x*cos(x))
assert anti(x*exp(2*x)/2 - exp(2*x)/4, x*exp(2*x)) and anti(exp(2*x)/2, exp(2*x)) and anti(exp(2*x)/4, exp(2*x)/2)
assert anti(x*log(x)-x, log(x))
assert anti(2*x*exp(x)-2*exp(x), 2*x*exp(x)) and anti(exp(x)*(x**2-2*x+2), x**2*exp(x)) and expand(x**2*exp(x)-(2*x*exp(x)-2*exp(x)) - exp(x)*(x**2-2*x+2)) == 0
assert anti(-x*cos(x)+sin(x), x*sin(x)) and not anti(-x*cos(x)-sin(x), x*sin(x))
u = Function("u")(x); v = Function("v")(x); assert z(diff(u*v, x) - (u*diff(v, x)+v*diff(u, x)))
b = E**2/2; i2 = (E**2-1)/4
assert simplify(b - i2 - (E**2+1)/4) == 0 and simplify((2*E**2-E**2+1)/4 - (E**2+1)/4) == 0 and quad(x*log(x), 1, E, (E**2+1)/4) and quad(x/2, 1, E, i2)
structure(S); print("SCA06 check: OK")
