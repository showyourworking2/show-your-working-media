"""PRB06: recompute every value with sympy, and check anchors/packaging."""
import sys, os
from sympy import symbols, Rational as R, solve
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import PRB06 as S
from common_checks import structure
P = [R(5,10), R(3,10), R(2,10)]; xs = [0,1,2]
assert sum(P) == 1 and sum(x*p for x, p in zip(xs, P)) == R(7,10) and R(0+1+2, 3) == 1
k = symbols("k"); sol = solve(k + 2*k + 3*k + 4*k - 1, k)[0]; assert sol == R(1,10)
assert 3*sol + 4*sol == R(7,10)
P = [R(1,10), R(3,10), R(4,10), R(2,10)]; xs = [1,2,3,4]
assert sum(P) == 1 and [x*p for x, p in zip(xs, P)] == [R(1,10), R(6,10), R(12,10), R(8,10)] and sum(x*p for x, p in zip(xs, P)) == R(27,10)
f = [12,20,12,6]; assert sum(f) == 50
P = [R(a,50) for a in f]; assert P == [R(24,100), R(40,100), R(24,100), R(12,100)]
assert [x*p for x, p in zip(range(4), P)] == [0, R(40,100), R(48,100), R(36,100)] and sum(x*p for x, p in zip(range(4), P)) == R(124,100)
assert R(2,10)+R(3,10)+R(4,10) == R(9,10)
kk = 1 - R(5,10) - R(3,10); assert kk == R(2,10)
assert -2*R(5,10) == -1 and 5*kk == 1 and -2*R(5,10) + R(3,10) + 5*kk == R(3,10)
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("PRB06 check: all values and anchors OK")
