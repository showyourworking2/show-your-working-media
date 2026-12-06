"""STA01: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import Rational as R
sys.path[:0] = [os.path.join(os.path.dirname(__file__), "../../engine"), os.path.join(os.path.dirname(__file__), "../../specs")]
import STA01 as S
# hook / back to hook: average of the postcodes
pc = [4000, 3000, 2000]; assert R(sum(pc), len(pc)) == 3000
# example 2: sleep data
d = [7, 8, 6, 9, 7, 8, 8, 7]; assert len(d) == 8 and sum(d) == 60 and R(sum(d), len(d)) == R(15, 2)
# classification answers used on screen (the type is fixed by counted vs measured vs ordered labels)
ANS = {"goals scored": "discrete numerical", "100 m time": "continuous numerical", "hair colour": "nominal categorical",
       "finishing place": "ordinal categorical", "drink ordered": "nominal categorical", "cup size": "ordinal categorical",
       "number of sugars": "discrete numerical", "waiting time": "continuous numerical", "postcode": "nominal categorical"}
html = " ".join(e[2] for sc in S.SCENES for e in sc["els"]).lower()
for k, v in ANS.items():
    if k != "postcode": assert k in html and v in html.rsplit(k, 1)[1][:120], k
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
print("STA01 check: all values and anchors OK")
