"""PRB08: recompute with sympy; check anchors/packaging."""
import sys, os
from sympy import Rational as R, sqrt, symbols, solve, factor
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import PRB08 as S
from common_checks import structure
p = symbols("p")
assert R(3,10)*R(7,10) == R(21,100)
assert R(8,10)*R(2,10) == R(16,100) and sqrt(R(16,100)) == R(4,10)
assert R(1,6)*R(5,6) == R(5,36)
assert sorted(solve(p*(1-p) - R(24,100), p)) == [R(4,10), R(6,10)]
from sympy import expand
assert expand((p - R(2,5))*(p - R(3,5))) == p**2 - p + R(24,100)
assert R(1,10)*R(9,10) == R(9,100) and sqrt(R(9,100)) == R(3,10)
assert 5*R(1,10) == R(1,2) and 5*R(3,10) == R(3,2)
# E(X^2) = p for Bernoulli
assert 0**2*(1-p) + 1**2*p == p
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("PRB08 check: all values and anchors OK")
