"""INT02: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import symbols, integrate, diff, simplify, log, Rational as R, expand_log, N
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import INT02 as S
from common_checks import structure
x = symbols("x", positive=True)
Z = lambda p, q: simplify(p - q) == 0
# hook: ln(3x-1) differentiates to 3/(3x-1); (1/3) ln(3x-1) is right
assert Z(diff(log(3*x - 1), x), 3/(3*x - 1)) and Z(diff(log(3*x - 1)/3, x), 1/(3*x - 1))
# idea / rules
a, b = symbols("a b", positive=True)
assert Z(diff(log(x), x), 1/x) and Z(diff(log(a*x + b)/a, x), 1/(a*x + b))
assert Z(diff(log(x**2 + 1), x), 2*x/(x**2 + 1))
assert Z(log(6) - log(3), log(2)) and Z(3*log(2), log(8))
# ex1
F1 = 3*log(x) + 2*log(2*x - 1)
assert Z(diff(F1, x), 3/x + 4/(2*x - 1)) and R(4, 2) == 2
# ex2
F2 = log(x**2 + 4)/2
assert Z(diff(F2, x), x/(x**2 + 4)) and Z(diff(x**2 + 4, x), 2*x)
# ex3
v = integrate(6/(3*x + 2), (x, 0, 2))
assert Z(v, 4*log(2)) and Z(2*(log(8) - log(2)), 2*log(4)) and Z(2*log(4), 4*log(2))
assert Z(integrate(6/(3*x + 2), x), 2*log(3*x + 2)) and 3*2 + 2 == 8
# mistakes
assert Z(diff(log(x**2 + 1), x), 2*x/(x**2 + 1)) and Z(diff(log(x**2 + 1)/2, x), x/(x**2 + 1))
# exam
g = 6/(2*x + 1) + 2*x/(x**2 + 1)
F4 = 3*log(2*x + 1) + log(x**2 + 1)
assert Z(diff(F4, x), g) and F4.subs(x, 0) == 0 and (F4 + 4).subs(x, 0) == 4
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
assert S.YT["title"].startswith("Integrals")
print("INT02 check: all values and anchors OK")
