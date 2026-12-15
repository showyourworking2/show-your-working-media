"""PRB02: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import Rational as R, FiniteSet
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import PRB02 as S
from common_checks import structure
# deck
deck = [(r, s) for r in range(1, 14) for s in "HDCS"]
heart = {c for c in deck if c[1] == "H"}; king = {c for c in deck if c[0] == 13}
assert len(deck) == 52 and len(heart) == 13 and len(king) == 4 and len(heart & king) == 1
assert R(len(heart | king), 52) == R(13, 52) + R(4, 52) - R(1, 52) == R(16, 52) == R(4, 13) != R(17, 52)
assert (len(heart - king), len(heart & king), len(king - heart), 52 - len(heart | king)) == (12, 1, 3, 36)
# die mutually exclusive
die = FiniteSet(1, 2, 3, 4, 5, 6)
P = lambda E: R(len(E), 6)
assert P({1} | {6}) == R(1, 6) + R(1, 6) == R(1, 3) and not ({1} & {6})
# example 1
pA, pB, pU = R(5, 10), R(4, 10), R(7, 10)
pI = pA + pB - pU
assert pA + pB == R(9, 10) and pI == R(2, 10) and pI != 0
# example 2 Karnaugh
pA, pB, pI = R(6, 10), R(3, 10), R(1, 10)
AnB_, A_nB, A_nB_ = pA - pI, pB - pI, 1 - (pA + pB - pI)
assert (AnB_, A_nB, A_nB_) == (R(5, 10), R(2, 10), R(2, 10))
assert 1 - pA == R(4, 10) and 1 - pB == R(7, 10) and pI + AnB_ + A_nB + A_nB_ == 1
assert pI + A_nB == pB and AnB_ + A_nB_ == R(7, 10)
assert 1 - A_nB_ == R(8, 10) == pA + pB - pI and AnB_ + A_nB == R(7, 10)
# mistakes
even, gt3 = {2, 4, 6}, {4, 5, 6}
assert P(even) + P(gt3) == 1 and P(even | gt3) == R(3, 6) + R(3, 6) - R(2, 6) == R(4, 6) == R(2, 3) and even & gt3 == {4, 6}
assert 1 - P({1}) == R(5, 6) and P({6}) == R(1, 6)
# exam
pA, pBc, pU = R(45, 100), R(6, 10), R(65, 100)
pB = 1 - pBc; pI = pA + pB - pU
assert pB == R(4, 10) and pA + pB == R(85, 100) and pI == R(2, 10) and pA - pI == R(25, 100) and pI != 0
structure(S)
print("PRB02 check: all values and anchors OK")
