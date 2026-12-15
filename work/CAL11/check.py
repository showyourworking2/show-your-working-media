"""CAL11: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import symbols, exp, diff, simplify, E, log, Rational as R, solve, N, Float
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import CAL11 as S
from common_checks import structure
x, t, k = symbols("x t k", real=True)
Z = lambda a, b: simplify(a - b) == 0
# hook / back to hook
assert Z(diff(exp(3*x), x), 3*exp(3*x))
wrong = 3*x*exp(3*x - 1)
assert wrong.subs(x, 0) == 0 and diff(exp(3*x), x).subs(x, 0) == 3
assert diff(3*x + 1, x) == 3 and (3*x + 1).subs(x, 0) == 1 == exp(3*x).subs(x, 0)   # tangent at x = 0
# idea
assert Z(diff(exp(x), x), exp(x))
assert exp(x).subs(x, 0) == 1 == diff(exp(x), x).subs(x, 0)
assert exp(x).subs(x, 1) == E == diff(exp(x), x).subs(x, 1) and round(float(E), 2) == 2.72
assert Z(E*x, E + E*(x - 1))  # tangent at x = 1 drawn as y = ex
# rules
assert Z(diff(exp(k*x), x), k*exp(k*x))
f = symbols("f", cls=__import__("sympy").Function)
assert Z(diff(exp(f(x)), x), diff(f(x), x)*exp(f(x)))
# example 1
y1 = 4*exp(5*x) - exp(-2*x)
assert Z(diff(y1, x), 20*exp(5*x) + 2*exp(-2*x)) and 4*5 == 20 and -(-2) == 2
assert diff(y1, x).subs(x, 0) == 22
# example 2
y2 = exp(x**2 - 4*x)
assert Z(diff(x**2 - 4*x, x), 2*x - 4) and Z(diff(y2, x), (2*x - 4)*exp(x**2 - 4*x))
assert solve(diff(y2, x), x) == [2] and y2.subs(x, 2) == exp(-4)
assert all(y2.subs(x, v) > y2.subs(x, 2) for v in [0, 1, 1.9, 2.1, 3, 4])   # lowest point
assert diff(y2, x).subs(x, R(19, 10)) < 0 < diff(y2, x).subs(x, R(21, 10))   # sign change - to +
# negative k: gradients flip sign
assert Z(diff(exp(-2*x), x), -2*exp(-2*x)) and diff(exp(-2*x), x).subs(x, 0) < 0
# example 3
P = 200*exp(R(3, 10)*t)
dP = diff(P, t)
assert Z(dP, 60*exp(R(3, 10)*t)) and R(3, 10)*200 == 60 and Z(dP, R(3, 10)*P)
r5 = dP.subs(t, 5)
assert Z(r5, 60*exp(R(3, 2))) and round(float(r5)) == 269
# mistakes
assert Z(diff(exp(x**2), x), 2*x*exp(x**2)) and not Z(diff(exp(x**2), x), exp(2*x))
M = 80*exp(-R(5, 100)*t)
assert Z(diff(M, t), -4*exp(-R(5, 100)*t)) and R(5, 100)*80 == 4
# exam
P = 1500*exp(R(4, 100)*t)
dP = diff(P, t)
assert Z(dP, 60*exp(R(4, 100)*t)) and Z(dP, R(4, 100)*P) and R(4, 100)*1500 == 60
ts = solve(dP - 120, t)
assert len(ts) == 1 and Z(ts[0], log(2)/R(4, 100)) and Z(ts[0], 25*log(2))
tv = float(ts[0]); assert str(tv).startswith("17.328") and round(tv, 1) == 17.3
assert Z(P.subs(t, ts[0]), 3000) and R(4, 100)*3000 == 120
structure(S)
assert S.YT["title"].startswith("Differentiating Exponentials")
for i in (2, 4): assert len(S.SCENES[i]["els"]) <= 7
print("CAL11 check: all values and anchors OK")
