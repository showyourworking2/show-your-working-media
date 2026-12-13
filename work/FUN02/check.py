"""FUN02: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import sqrt, simplify, radsimp, expand, nsimplify, Integer, N
sys.path[:0] = [os.path.join(os.path.dirname(__file__), "../../engine"), os.path.join(os.path.dirname(__file__), "../../specs")]
import FUN02 as S
eq = lambda a, b: simplify(a - b) == 0
# hook / back to hook
assert eq(4/(3 - sqrt(5)), 3 + sqrt(5)) and 3**2 - 5 == 4
assert eq(4*(3 + sqrt(5))/4, 3 + sqrt(5)) and round(float(3 + sqrt(5)), 3) == 5.236 and round(float(4/(3 - sqrt(5))), 3) == 5.236
assert simplify((4*sqrt(5))/(3*sqrt(5) - 5)).has(sqrt(5))  # x root 5 doesn't clear it
# idea
assert sqrt(9) == 3 and not sqrt(2).is_rational and not sqrt(7).is_rational and not sqrt(10).is_rational
assert sqrt(72) == 6*sqrt(2) and 72 % 36 == 0 and sqrt(36) == 6
for n in (72,):  # 36 is the biggest perfect square factor
    assert max(k*k for k in range(1, 9) if n % (k*k) == 0) == 36
# example 1
assert sqrt(50) == 5*sqrt(2) and sqrt(18) == 3*sqrt(2) and sqrt(8) == 2*sqrt(2)
assert eq(sqrt(50) + sqrt(18) - sqrt(8), 6*sqrt(2)) and 5 + 3 - 2 == 6
# example 2
assert expand((2*sqrt(3) + 1)*(sqrt(3) - 4)) == 2 - 7*sqrt(3)
assert 2*sqrt(3)*sqrt(3) == 6 and 2*sqrt(3)*(-4) == -8*sqrt(3) and 6 - 4 == 2 and -8 + 1 == -7
# rationalising
assert eq(6/sqrt(3), 2*sqrt(3)) and sqrt(3)*sqrt(3) == 3 and eq(6*sqrt(3)/3, 2*sqrt(3))
# conjugate
assert eq(5/(sqrt(7) + sqrt(2)), sqrt(7) - sqrt(2)) and expand((sqrt(7) + sqrt(2))*(sqrt(7) - sqrt(2))) == 5 and 7 - 2 == 5
# mistakes
assert sqrt(9 + 16) == 5 and sqrt(9) + sqrt(16) == 7
assert expand((sqrt(3) + 1)**2) == 4 + 2*sqrt(3)
# exam
f = (sqrt(3) + 1)/(sqrt(3) - 1)
assert eq(f, 2 + sqrt(3)) and expand((sqrt(3) - 1)*(sqrt(3) + 1)) == 2 and eq((4 + 2*sqrt(3))/2, 2 + sqrt(3))
assert round(float(f), 3) == 3.732 and round(float(2 + sqrt(3)), 3) == 3.732
# anchors and packaging
for si, sc in enumerate(S.SCENES):
    for (bi, kind, html, at, extra) in sc["els"]:
        assert bi < len(sc["beats"]), (si, bi)
        if at: assert at in sc["beats"][bi], (si, bi, at)
    if sc.get("right"): assert sc["right_at"] in sc["beats"][sc["right_beat"]], si
    if "pause" in sc: assert "Pause the video" in sc["beats"][sc["pause"]]
assert 7 <= len(S.SCENES) <= 10
assert len(S.YT["chapters"]) == len(S.SCENES)
assert len(S.YT["title"]) <= 60, len(S.YT["title"])
assert "<" not in S.YT["hook"] and ">" not in S.YT["hook"]
assert len(S.THUMB["title_a"] + S.THUMB["title_b"]) <= 22 and len(S.THUMB["stamp_small"]) <= 10
words = sum(len(b.split()) for sc in S.SCENES for b in sc["beats"]); print("words", words, "≈ min", round(words / 150, 1))
print("FUN02 check: all values and anchors OK")
