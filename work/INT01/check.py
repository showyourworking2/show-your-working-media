"""INT01: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import symbols, integrate, diff, simplify, exp, sin, cos, Rational as R, S as SS
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import INT01 as S
from common_checks import structure
x, k = symbols("x k", real=True)
a, b = symbols("a b", real=True, nonzero=True)
Z = lambda p, q: simplify(p - q) == 0
# hook
assert Z(diff(sin(3*x), x), 3*cos(3*x)) and Z(diff(sin(3*x)/3, x), cos(3*x))
# idea
kk = symbols("kk", nonzero=True)
assert Z(diff(exp(kk*x)/kk, x), exp(kk*x)) and Z(diff(-cos(kk*x)/kk, x), sin(kk*x)) and Z(diff(sin(kk*x)/kk, x), cos(kk*x))
assert Z(diff(exp(kk*x), x), kk*exp(kk*x)) and Z(diff(cos(kk*x), x), -kk*sin(kk*x))
# rules
n = symbols("n", real=True)
assert Z(diff(exp(a*x + b)/a, x), exp(a*x + b))
assert Z(diff((a*x + b)**(n + 1)/(a*(n + 1)), x), (a*x + b)**n)
# ex1
F1 = 2*exp(2*x) + 3*exp(-x); assert Z(diff(F1, x), 4*exp(2*x) - 3*exp(-x)) and Z(4/R(2), 2) and Z(-3/R(-1), 3)
# ex2
F2 = -R(3, 2)*cos(2*x) + sin(4*x); assert Z(diff(F2, x), 3*sin(2*x) + 4*cos(4*x))
assert Z(diff(-R(3, 2)*cos(2*x), x), 3*sin(2*x)) and Z(diff(sin(4*x), x), 4*cos(4*x))
# ex3
g = 8*(2*x - 1)**3 + 2*exp(2*x - 1); F3 = (2*x - 1)**4 + exp(2*x - 1)
assert Z(diff(F3, x), g) and R(8, 2*4) == 1 and R(2, 2) == 1
assert F3.subs(x, R(1, 2)) == 1 and 1 + 3 == 4
f3 = F3 + 3; assert f3.subs(x, R(1, 2)) == 4
# mistakes
assert Z(diff(exp(2*x), x), 2*exp(2*x)) and Z(diff(exp(2*x)/2, x), exp(2*x))
assert Z(diff(cos(x), x), -sin(x)) and Z(diff(-cos(x), x), sin(x))
# exam
g4 = 4*cos(2*x) - 6*exp(-3*x); F4 = 2*sin(2*x) + 2*exp(-3*x)
assert Z(diff(F4, x), g4) and Z(-6/R(-3), 2) and F4.subs(x, 0) == 2 and 0 + 2 + 3 == 5
f4 = F4 + 3; assert f4.subs(x, 0) == 5 and Z(diff(f4, x), g4)
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
assert S.YT["title"].startswith("Antiderivatives")
print("INT01 check: all values and anchors OK")
