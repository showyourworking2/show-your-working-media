"""FUN12: recompute every value shown or spoken; check anchors/packaging."""
import sys, os
from sympy import factorial as F, binomial as C, Rational as R, ff
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import FUN12 as S
from common_checks import structure
from itertools import permutations, combinations
P = lambda n, r: ff(n, r)
# hook / back to hook
assert F(8) == 40320
assert F(7) == 5040 and F(2) == 2 and F(7) * F(2) == 10080
assert F(8) - 10080 == 30240
# brute force: 8 people, A(0) and B(1) adjacent
adj = sum(1 for p in permutations(range(8)) if abs(p.index(0) - p.index(1)) == 1)
assert adj == 10080
# principles
assert 3 * 4 == 12 and 3 + 2 == 5
# three tools
assert F(5) == 120 == 5*4*3*2*1
assert P(10, 3) == 10*9*8 == 720 == F(10) / F(7)
assert C(10, 3) == 120 == R(720, F(3)) and F(3) == 6
# example 1
assert P(9, 4) == 9*8*7*6 == 3024
assert 8*7*6 == 336 and 4*336 == 1344
nums = [p for p in permutations(range(1, 10), 4)]
assert len(nums) == 3024 and sum(1 for p in nums if p[3] % 2 == 0) == 1344
# example 2
assert C(11, 4) == 330 and C(5, 2) == 10 and C(6, 2) == 15 and 10*15 == 150
people = ["g"]*5 + ["b"]*6
assert sum(1 for c in combinations(range(11), 4) if sum(people[i] == "g" for i in c) == 2) == 150
assert R(150, 330) == R(5, 11)
# mistakes
assert C(10, 2) == 45 and P(10, 2) == 90 and C(5, 2) + C(6, 2) == 25
# exam: NUMBERS
w = "NUMBERS"; assert len(set(w)) == 7 and sorted(ch for ch in w if ch in "AEIOU") == ["E", "U"]
assert F(5) == 120 and 2 * 120 == 240
good = sum(1 for p in permutations(w) if p[0] in "AEIOU" and p[-1] in "AEIOU")
assert good == 240 and R(240, 5040) == R(1, 21)
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
assert len(S.YT["title"]) <= 60 and len(S.THUMB["title_a"] + S.THUMB["title_b"]) <= 22
for k in ("title", "hook"): assert "<" not in S.YT[k] and ">" not in S.YT[k]
print("FUN12 check: all values and anchors OK")
