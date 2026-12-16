"""CAL06: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import symbols, pi, diff, simplify, solveset, Rational as R, S as SS, N, cbrt
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import CAL06 as S
from common_checks import structure
x, r = symbols("x r", positive=True)
Z = lambda a, b: simplify(a - b) == 0
# box / hook
V = x*(12 - 2*x)**2
assert Z(V, 4*x**3 - 48*x**2 + 144*x)
d = diff(V, x); assert Z(d, 12*x**2 - 96*x + 144) and Z(d, 12*(x - 2)*(x - 6))
assert set(solveset(d, x, SS.Reals)) == {2, 6}
assert (12 - 2*6) == 0 and V.subs(x, 6) == 0
assert Z(diff(V, x, 2), 24*x - 96) and diff(V, x, 2).subs(x, 2) == -48
assert V.subs(x, 2) == 128 and 2*8**2 == 128
# ex1 fence
A = x*(120 - 2*x); assert Z(A, 120*x - 2*x**2)
assert Z(diff(A, x), 120 - 4*x) and set(solveset(diff(A, x), x, SS.Reals)) == {30}
assert diff(A, x, 2) == -4 and A.subs(x, 30) == 1800 and 120 - 2*30 == 60 and 30*60 == 1800
# ex2 can
h = 500/(pi*r**2); Sa = 2*pi*r**2 + 2*pi*r*h
assert Z(Sa, 2*pi*r**2 + 1000/r)
dA = diff(Sa, r); assert Z(dA, 4*pi*r - 1000/r**2)
r0 = cbrt(250/pi); assert Z(dA.subs(r, r0), 0)
assert round(float(r0), 2) == 4.30
assert Z(diff(Sa, r, 2), 4*pi + 2000/r**3) and diff(Sa, r, 2).subs(r, r0) > 0
assert round(float(Sa.subs(r, r0))) == 349, float(Sa.subs(r, r0))
# ex3 endpoints
t = symbols("t", real=True)
P = 2*t**3 - 9*t**2 + 12*t
assert Z(diff(P, t), 6*t**2 - 18*t + 12) and Z(diff(P, t), 6*(t - 1)*(t - 2)) and set(solveset(diff(P, t), t, SS.Reals)) == {1, 2}
assert P.subs(t, 1) == 5 and P.subs(t, 2) == 4 and P.subs(t, 0) == 0 and P.subs(t, 3) == 9
assert 54 - 81 + 36 == 9 and 2*27 == 54
assert max(P.subs(t, v) for v in [0, 1, 2, 3]) == 9
# exam tank
h2 = 32/x**2; S2 = x**2 + 4*x*h2
assert Z(S2, x**2 + 128/x) and Z(diff(S2, x), 2*x - 128/x**2)
assert set(solveset(diff(S2, x), x, SS.Reals)) == {4} and 4**3 == 64
assert Z(diff(S2, x, 2), 2 + 256/x**3) and diff(S2, x, 2).subs(x, 4) == 6
assert h2.subs(x, 4) == 2 and S2.subs(x, 4) == 48
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
assert S.YT["title"].startswith("Optimisation")
print("CAL06 check: all values and anchors OK")
