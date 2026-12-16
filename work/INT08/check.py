"""INT08: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import symbols, integrate, diff, simplify, Rational as R, solve, factor
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import INT08 as S
from common_checks import structure
t = symbols("t", real=True)
Z = lambda p, q: simplify(p - q) == 0

def pieces(v, a, b):
    zs = sorted(z for z in solve(v, t) if a < z < b)
    pts = [a] + zs + [b]
    F = integrate(v, t)
    ps = [F.subs(t, pts[i + 1]) - F.subs(t, pts[i]) for i in range(len(pts) - 1)]
    return F, pts, ps

# hook / back to hook
v0 = t**2 - 4*t + 3
F, pts, ps = pieces(v0, 0, 4)
assert pts == [0, 1, 3, 4] and ps == [R(4, 3), -R(4, 3), R(4, 3)]
assert sum(ps) == R(4, 3) and sum(abs(p) for p in ps) == 4
assert Z(v0, (t - 1)*(t - 3)) and Z(F, t**3/3 - 2*t**2 + 3*t)
assert [F.subs(t, k) for k in (0, 1, 3, 4)] == [0, R(4, 3), 0, R(4, 3)]
# example 1
assert integrate(12 - 2*t, (t, 0, 5)) == 35 and 12*5 - 25 == 35 and 20 + 35 == 55
# example 2
v2 = t**2 - 6*t + 8
F2, pts2, ps2 = pieces(v2, 0, 5)
assert Z(v2, (t - 2)*(t - 4)) and pts2 == [0, 2, 4, 5]
assert Z(F2, t**3/3 - 3*t**2 + 8*t)
assert [F2.subs(t, k) for k in (0, 2, 4, 5)] == [0, R(20, 3), R(16, 3), R(20, 3)]
assert sum(ps2) == R(20, 3) and ps2 == [R(20, 3), -R(4, 3), R(4, 3)] and sum(abs(p) for p in ps2) == R(28, 3)
# example 3
a3 = 6*t - 4
v3 = integrate(a3, t) + 5; assert Z(v3, 3*t**2 - 4*t + 5) and v3.subs(t, 0) == 5
s3 = integrate(v3, t) + 2; assert Z(s3, t**3 - 2*t**2 + 5*t + 2) and s3.subs(t, 0) == 2
assert s3.subs(t, 2) == 12 and 8 - 8 + 10 + 2 == 12
# mistakes
assert integrate(v3, (t, 0, 2)) == 10 and 2 + 10 == 12
# exam
v4 = t**2 - 5*t + 4
F4, pts4, ps4 = pieces(v4, 0, 5)
assert Z(v4, (t - 1)*(t - 4)) and pts4 == [0, 1, 4, 5]
assert Z(F4, t**3/3 - 5*t**2/2 + 4*t)
assert [F4.subs(t, k) for k in (0, 1, 4, 5)] == [0, R(11, 6), -R(8, 3), -R(5, 6)]
assert ps4 == [R(11, 6), -R(9, 2), R(11, 6)] and R(11, 6) + R(27, 6) + R(11, 6) == R(49, 6)
assert sum(abs(p) for p in ps4) == R(49, 6)
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
assert S.YT["title"].startswith("Integration")
print("INT08 check: all values and anchors OK")
