"""PRB04: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import Rational as R, symbols, solve, Eq
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import PRB04 as S
from common_checks import structure
# hook / back to hook: mutually exclusive, P(A)=0.4, P(B)=0.3
pA, pB, pI = R(4, 10), R(3, 10), 0
assert pA * pB == R(12, 100) and pI != pA * pB
assert pI / pA == 0  # P(B | A) = 0: if A happens, B didn't
assert 1 - pA - pB == R(3, 10)  # valid (neither region non-negative)
# example 1
pA, pB, pI = R(5, 10), R(6, 10), R(3, 10)
assert pA * pB == R(3, 10) == pI and pI / pB == R(5, 10) == pA
# example 2: fair die
die = range(1, 7)
A = {x for x in die if x % 2 == 0}; B = {x for x in die if x < 5}; C = {x for x in die if x > 3}
P = lambda E: R(len(E), 6)
assert A == {2, 4, 6} and B == {1, 2, 3, 4} and C == {4, 5, 6}
assert P(A) == R(1, 2) and P(B) == R(2, 3) and P(C) == R(1, 2)
assert A & B == {2, 4} and P(A & B) == R(2, 6) == R(1, 3) == P(A) * P(B)
assert A & C == {4, 6} and P(A & C) == R(1, 3) and P(A) * P(C) == R(1, 4) != R(1, 3)
# example 3
p = symbols("p")
pA, pU = R(4, 10), R(7, 10)
sol = solve(Eq(pU, pA + p - pA * p), p); assert sol == [R(1, 2)]
assert pU - pA == R(3, 10) and 1 - pA == R(6, 10)
assert pA * R(1, 2) == R(2, 10) and pA + R(1, 2) - R(2, 10) == R(7, 10)
# mistakes
assert R(1, 2) * R(1, 2) == R(1, 4) != P(A & C) == R(1, 3)
assert R(4, 10) + R(5, 10) == R(9, 10) != R(7, 10)
# exam
pA, pAnB = R(6, 10), R(42, 100)
pI = pA - pAnB; assert pI == R(18, 100)
pB = pI / pA; assert pB == R(3, 10)
assert pA + pB - pI == R(72, 100)
assert 1 - pA == R(4, 10) and 1 - pB == R(7, 10) and (1 - pA) * (1 - pB) == R(28, 100) and 1 - R(28, 100) == R(72, 100) == pA + pB - pI
structure(S)
assert "Next up: Tree diagrams and the law of total probability →" in str(S.SCENES[-1]["els"])
assert S.SCENES[-1]["beats"][-1].endswith("the Show Your Working study guide for your course is linked below. See you in the next one.")
assert S.YT["title"].startswith("Independent Events")
import re
assert not re.search(r"[Yy]ear \d", str(S.SCENES) + str(S.YT) + str(S.THUMB))
print("PRB04 check: all values and anchors OK")
