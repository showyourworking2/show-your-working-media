"""PRB10: recompute with sympy; check anchors/packaging."""
import sys, os
from sympy import Rational as R, sqrt, N, log
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import PRB10 as S
from common_checks import structure
assert R(42,10)/6 == R(7,10) and 1 - R(7,10) == R(3,10) and R(6)/R(3,10) == 20
assert 20*R(3,10)*R(7,10) == R(42,10)
assert R(8)/R(4,10) == 20 and 20*R(4,10)*R(6,10) == R(48,10)
assert R(3,12) == R(1,4) and 1 - R(1,4) == R(3,4) and R(12)/R(3,4) == 16 and 16*R(3,4)*R(1,4) == 3
assert abs(N(log(R(1,10))/log(R(8,10))) - 10.3189) < 1e-3
assert R(8,10)**10 > R(1,10) > R(8,10)**11
assert R(72,10)/12 == R(6,10) and 1 - R(6,10) == R(4,10) and R(12)/R(4,10) == 30 and 30*R(4,10)*R(6,10) == R(72,10)
assert abs(N(sqrt(R(72,10))) - 2.683) < 1e-3
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("PRB10 check: all values and anchors OK")
