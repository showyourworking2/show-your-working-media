"""PRB03: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import Rational as R
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import PRB03 as S
from common_checks import structure
# hook
n, C, P, both = 50, 30, 20, 12
assert (C - both, both, P - both, n - (C + P - both)) == (18, 12, 8, 12)
assert R(both, P) == R(3, 5) != R(both, n) and R(both, C) == R(2, 5)
# example 1
pA, pB, pI = R(5, 10), R(4, 10), R(1, 10)
assert pI / pB == R(25, 100) and pI / pA == R(2, 10)
# example 2 table
bl, bo, nl, no = 12, 18, 8, 42
assert bl + bo == 30 and nl + no == 50 and bl + nl == 20 and bo + no == 60 and bl + bo + nl + no == 80
assert R(bl, bl + bo) == R(2, 5) and R(bl, bl + nl) == R(3, 5)
# example 3 marbles
from itertools import permutations
bag = ["R"] * 5 + ["B"] * 3
pairs = list(permutations(range(8), 2))
assert R(sum(bag[i] == bag[j] == "R" for i, j in pairs), len(pairs)) == R(5, 8) * R(4, 7) == R(20, 56) == R(5, 14)
# mistakes
assert R(1, 10) / R(5, 10) == R(1, 5) != R(1, 4) and R(5, 8) * R(5, 8) != R(5, 14)
# exam
pA, pB, pU = R(6, 10), R(5, 10), R(8, 10)
pI = pA + pB - pU
assert pI == R(3, 10) and pI / pB == R(6, 10) == pA and pA - pI == R(3, 10) and (pA - pI) / pA == R(1, 2)
assert pI == pA * pB  # independence teaser is true
structure(S)
print("PRB03 check: all values and anchors OK")
