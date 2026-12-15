"""TRG07: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import pi, Rational as R, sin, cos, sqrt, simplify, symbols, solveset, Interval, Union, N, maximum, minimum, S as SS
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import TRG07 as S
from common_checks import structure
t = symbols("t", real=True)
# tide model
d = 2 * cos(pi * t / 6) + 3
assert (5 + 1) / 2 == 3 and (5 - 1) / 2 == 2 and 2 * pi / 12 == pi / 6
assert d.subs(t, 0) == 5 and d.subs(t, 6) == 1 and d.subs(t, 12) == 5 and d.subs(t, 2) == 4 and cos(pi / 3) == R(1, 2)
# example 2
sol = solveset(d >= 4, t, Interval(0, 12))
# sympy drops the closed end point 12 (solveset quirk), so check the set by measure and end points
assert sol.measure == 4 and Interval(0, 2).is_subset(sol) and Interval.Ropen(10, 12).is_subset(sol), sol
assert all(d.subs(t, v) >= 4 for v in (0, 2, 10, 12)) and all(d.subs(t, v) < 4 for v in (R(5, 2), 6, R(19, 2)))
assert cos(pi / 3) == R(1, 2) and cos(5 * pi / 3) == R(1, 2) and pi / 3 * 6 / pi == 2 and 5 * pi / 3 * 6 / pi == 10
# example 3
T = 20 - 6 * cos(pi / 12 * (t - 4))
assert (14 + 26) / 2 == 20 and (26 - 14) / 2 == 6 and 2 * pi / 24 == pi / 12 and 16 - 4 == 12
assert T.subs(t, 4) == 14 and T.subs(t, 16) == 26 and T.subs(t, 0) == 17 and cos(-pi / 3) == R(1, 2)
assert minimum(T, t, Interval(0, 24)) == 14 and maximum(T, t, Interval(0, 24)) == 26
# Ferris wheel
h = 22 - 20 * cos(pi * t / 5)
assert 22 + 20 == 42 and 22 - 20 == 2 and 2 * pi / 10 == pi / 5 and h.subs(t, 0) == 2 and h.subs(t, 5) == 42
h4 = h.subs(t, 4)
assert abs(float(-20 * cos(4 * pi / 5)) - 16.18) < 0.005 and round(float(h4), 1) == 38.2, N(h4)
assert round(float(cos(4 * pi / 5)), 3) == -0.809 and round(-20 * -0.809, 1) == 16.2 and cos(-pi / 3) == cos(pi / 3)
# mistakes
assert 5 - 1 == 4 and R(5 - 1, 2) == 2
# exam
D = 12 + 2 * cos(2 * pi * t / 365)
assert minimum(D, t, Interval(0, 365)) == 10 and maximum(D, t, Interval(0, 365)) == 14
u = symbols("u", real=True)
s2 = solveset(cos(u) > R(1, 2), u, Interval(0, 2 * pi))
assert Interval.Ropen(0, pi / 3).is_subset(s2) and Interval.open(5 * pi / 3, 2 * pi).is_subset(s2) and cos(2 * pi) == 1  # (sympy drops the end point 2π)
assert s2.measure / (2 * pi) == R(1, 3) and (pi / 3 + pi / 3) == 2 * pi / 3
st = solveset(D > 13, t, Interval(0, 365))
assert abs(float(st.measure) / 365 - 1 / 3) < 1e-9, st
assert 3.5 < 365 / 3 / 30.4 < 4.5  # "about four months"
structure(S)
print("TRG07 check: all values and anchors OK")
