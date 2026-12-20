"""FIN08: recompute with sympy; check anchors/packaging."""
import sys, os
from sympy import Rational as R, symbols, solve, ceiling
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import FIN08 as S
from common_checks import structure
n, r = symbols("n r")
# hook
assert 5000*R(4,100) == 200 and solve(5000*R(4,100)*n - 5000, n) == [25]
# example 1
assert R(30,12) == R(5,2) and 8000*R(35,1000)*R(5,2) == 700
# example 2
assert 2400*R(7,2) == 8400 and solve(2400*r*R(7,2) - 378, r) == [R(45,1000)]
# example 3
D = R(12,100)*36000; assert D == 4320 and 36000 - D*5 == 14400
x = solve(36000 - D*n - 10000, n)[0]; assert 6.01 < float(x) < 6.02 and ceiling(x) == 7
assert 36000 - D*6 == 10080 and 36000 - D*7 == 5760
# graphs plotted in $ thousands
assert R(36) - R(432,100)*5 == R(144,10) and 5 + R(2,10)*25 == 10
# mistakes
assert 8000*R(35,1000)*30 == 8400 and 36000 - D == 31680
# exam
assert 350*3 == 1050 and 2400 - 1050 == 1350 and 2400 - 650 == 1750 and R(1750, 350) == 5
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("FIN08 check: all values and anchors OK")
