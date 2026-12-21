"""SEQ03: recompute every value shown or spoken; check anchors/packaging."""
import sys, os
from sympy import Rational as R, symbols, solve, integer_log
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import SEQ03 as S
from common_checks import structure
t = lambda a, r, n: a * R(str(r)) ** (n - 1)
assert [t(1, 2, k) for k in (1, 2, 3, 4)] == [1, 2, 4, 8]
assert t(1, 2, 30) == 2**29 == 536870912 and R(2**29, 100) == R("5368709.12")
assert (2**30 - 2**29) / 100 > 5e6 and t(1, 2, 31) == 2**30
assert [t(3, 2, k) for k in (1, 2, 3, 4)] == [3, 6, 12, 24]
assert [t(5, 3, k) for k in (1, 2, 3, 4)] == [5, 15, 45, 135] and 3**7 == 2187 and t(5, 3, 8) == 10935
f = [t(800, "0.85", k) for k in range(1, 12)]
assert round(f[5]) == 355 and round(f[8]) == 218 and round(f[9]) == 185
assert min(k for k in range(1, 12) if f[k - 1] < 200) == 10
r, a = symbols("r a", real=True)
assert solve([a * r**2 - 20, a * r**5 - 160], [a, r], dict=True) == [{a: 5, r: 2}]
assert R(2560, 5) == 512 == 2**9 and t(5, 2, 10) == 2560
assert S.dots(1, 2, 6)[-1] == (6, 32) and S.dots(32, .5, 6)[-1] == (6, 1)
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("SEQ03 check: all values and anchors OK")
