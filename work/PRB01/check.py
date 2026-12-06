"""PRB01: recompute every value shown or spoken, and check anchors."""
import sys, os
from sympy import Rational as R, FiniteSet as FS
sys.path[:0] = [os.path.join(os.path.dirname(__file__), "../../engine"), os.path.join(os.path.dirname(__file__), "../../specs")]
import PRB01 as S
X = FS(1, 2, 3, 4, 5, 6); A = FS(2, 4, 6); B = FS(4, 5, 6)
assert R(len(A), len(X)) == R(1, 2)
assert X - A == FS(1, 3, 5) and A | B == FS(2, 4, 5, 6) and A & B == FS(4, 6)
assert A - B == FS(2) and B - A == FS(5) and X - (A | B) == FS(1, 3)
assert R(len(A | B), 6) == R(2, 3) and R(len(A & B), 6) == R(1, 3) and R(len(X - A), 6) == R(1, 2)
# class of 30
n, s, m, both = 30, 18, 12, 5
assert n - s - m == 0                      # the wrong move
so, mo = s - both, m - both; assert (so, mo) == (13, 7)
inside = so + both + mo; assert inside == 25 and n - inside == 5
assert R(5, 30) == R(1, 6) and R(13, 30) == R(13, 30) and R(25, 30) == R(5, 6) and 1 - R(1, 6) == R(5, 6)
assert s + m == 30 and s + m - both == 25
# table rows/cols
assert both + so == s and mo + 5 == 12 and both + mo == m and so + 5 == 18 and s + 12 == 30
assert R(2, 6) != R(4, 6)
# exam
N, C, P, nei = 40, 22, 15, 9
U = N - nei; assert U == 31
bth = C + P - U; assert C + P == 37 and bth == 6
assert R(U, N) == R(31, 40)
co = C - bth; assert co == 16 and R(co, N) == R(2, 5)
assert P - bth == 9 and co + bth + (P - bth) + nei == N
for si, sc in enumerate(S.SCENES):
    for (bi, kind, html, at, extra) in sc["els"]:
        assert bi < len(sc["beats"]), (si, bi)
        if at: assert at in sc["beats"][bi], (si, bi, at)
    if sc.get("right"): assert sc["right_at"] in sc["beats"][sc["right_beat"]], si
assert len(S.YT["chapters"]) == len(S.SCENES)
assert len(S.YT["title"]) <= 60, len(S.YT["title"])
assert "<" not in S.YT["hook"] and ">" not in S.YT["hook"]
assert len(S.THUMB["title_a"] + S.THUMB["title_b"]) <= 22
print("PRB01 check: all values and anchors OK")
