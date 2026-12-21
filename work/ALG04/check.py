"""ALG04: recompute with sympy; check anchors/packaging."""
import sys, os
from sympy import *
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
D = lambda s: Rational(str(s))
import ALG04 as S
t, d, n, c = symbols("t d n c")
# candle
Hh = 24 - D("1.5")*t; assert Hh.subs(t, 20) == -6 and solve(Hh, t) == [16] and Hh.subs(t, 0) == 24
# taxi
C = D("2.5")*d + D("4.2")
assert C.subs(d, 0) == D("4.2") and C.subs(d, 12) == D("34.2") and D("2.5")*12 == 30 and solve(C - D("24.2"), d) == [8] and D("24.2") - D("4.2") == 20
# pool
m = Rational(95 - 50, 5 - 2); assert m == 15 and solve(50 - (m*2 + c), c) == [20]
P = 15*t + 20; assert [P.subs(t, k) for k in (0, 2, 4, 5, 12)] == [20, 50, 80, 95, 200] and solve(P - 140, t) == [8]
# mistakes
assert C.subs(d, 800) == D("2004.2") and C.subs(d, D("0.8")) == D("6.2")
# flyers
m = Rational(110 - 65, 250 - 100); assert m == D("0.3") and solve(65 - (m*100 + c), c) == [35]
F = m*n + 35; assert F.subs(n, 100) == 65 and F.subs(n, 250) == 110 and F.subs(n, 200) == 95 and m*200 == 60 and 100 < 200 < 250 and F.subs(n, 2000) == 635
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("ALG04 check: all values and anchors OK")
