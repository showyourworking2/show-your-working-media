"""FIN01: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import Rational as R, Integer as I
sys.path[:0] = [os.path.join(os.path.dirname(__file__), "../../engine"), os.path.join(os.path.dirname(__file__), "../../specs")]
import FIN01 as S
rate = R("24.80")
# hook / back to hook
normal = 38 * rate; th = 4 * R(3, 2) * rate; dt = 3 * 2 * rate
assert normal == R("942.40") and th == R("148.80") and dt == R("148.80")
assert normal + th + dt == 1240
assert 38 + 4 + 3 == 45 and 45 * rate == 1116 and 1240 - 1116 == 124
# salary conversions
assert R(78000, 52) == 1500 and R(78000, 26) == 3000 and R(78000, 12) == 6500 and 4 * 1500 == 6000
assert 1500 * 52 / I(12) == 6500
# example 1
assert 2880 * 26 == 74880 and 6200 * 12 == 74400 and 74880 - 74400 == 480 and 2 * 2880 < 6200
# example 2
assert 42 + 38 + 45 + 40 + 35 == 200 and 200 * R("3.40") == 680 and R(680, 40) == 17
# example 3
assert 18500 - 5000 == 13500 and R(4, 100) == R("0.04") and R("0.04") * 13500 == 540 and 450 + 540 == 990
# mistakes
assert R("0.4") == R(40, 100) and R("0.4") * 13500 == 5400
# exam
wk = R(67600, 52); assert wk == 1300 and 4 * wk == 5200
assert R("17.5") / 100 == R("0.175") and R("0.175") * 5200 == 910 and 5200 + 910 == 6110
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
print("FIN01 check: all values and anchors OK")
