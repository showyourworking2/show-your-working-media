"""PRB09: recompute with sympy; check anchors/packaging."""
import sys, os
from sympy import Rational as R, sqrt, binomial, N
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import PRB09 as S
from common_checks import structure
assert R(1,2)**4 == R(1,16) and binomial(4,2) == 6 and 6*R(1,16) == R(3,8)
assert binomial(5,2) == 10 and R(3,10)**2 == R(9,100) and R(7,10)**3 == R(343,1000)
assert 10*R(9,100)*R(343,1000) == R(3087,10000)
assert 10*R(2,10) == 2 and 10*R(2,10)*R(8,10) == R(16,10) and abs(N(sqrt(R(16,10))) - 1.2649) < 1e-3
assert R(5,6)**3 == R(125,216) and 1 - R(125,216) == R(91,216) and abs(N(R(91,216)) - 0.4213) < 1e-3
assert binomial(8,3) == 56 and R(1,4)**3 == R(1,64) and R(3,4)**5 == R(243,1024)
p = binomial(8,3)*R(1,4)**3*R(3,4)**5
assert abs(N(p) - 0.2076) < 1e-4
assert 8*R(1,4) == 2 and 8*R(1,4)*R(3,4) == R(3,2)
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("PRB09 check: all values and anchors OK")
