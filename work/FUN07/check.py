"""FUN07: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import Symbol, Abs, solveset, S as SS, expand, diff, solve, Piecewise, FiniteSet, Interval
sys.path[:0] = [os.path.join(os.path.dirname(__file__), "../../engine"), os.path.join(os.path.dirname(__file__), "../../specs")]
import FUN07 as S
x = Symbol("x", real=True); R = SS.Reals
# hook / back to hook
assert solveset(Abs(2*x - 3) - 5, x, R) == FiniteSet(-1, 4)
assert solve(2*x - 3 - 5, x) == [4] and solve(2*x - 3 + 5, x) == [-1] and 2*4 - 3 == 5 and abs(2*(-1) - 3) == 5
# idea
assert abs(4) == 4 and abs(-4) == 4
# graphs: corner of |x-2|+1
assert (Abs(x - 2) + 1).subs(x, 2) == 1
assert solveset(Abs(x**2 - 4), x, R) == FiniteSet(-2, 2)
# example 1 hybrid
f = Piecewise((x + 3, x < -1), (x**2 + 1, x <= 2), (5, True))
assert f.subs(x, -3) == 0 and f.subs(x, 1) == 2
assert (x + 3).subs(x, -1) == 2 == (x**2 + 1).subs(x, -1) and (x**2 + 1).subs(x, 2) == 5
assert S._hyb(-3) == 0 and S._hyb(1) == 2 and S._hyb(2) == 5 and S._hyb(3) == 5
# example 2
g = x**2 - 2*x - 3
assert expand((x - 3)*(x + 1)) == g and sorted(solve(g, x)) == [-1, 3]
assert solve(diff(g, x), x) == [1] and g.subs(x, 1) == -4 and abs(g.subs(x, 1)) == 4 and g.subs(x, 0) == -3
assert solveset(g < 0, x, R) == Interval.open(-1, 3)
# mistakes
assert abs(2 - 5) == 3 and 2 + 5 == 7
# exam
assert solveset(Abs(x - 1) - (2*x + 1), x, R) == FiniteSet(0)
assert solve(x - 1 - (2*x + 1), x) == [-2] and solve(x - 1 + (2*x + 1), x) == [0]
assert abs(-2 - 1) == 3 and 2*(-2) + 1 == -3 and abs(0 - 1) == 1 and 2*0 + 1 == 1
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
sw = sum(len(b.split()) for i in S.SHORTS[0]["scenes"] for b in S.SCENES[i]["beats"]); print("short words", sw, "≈ s", round(sw / 2.5))
print(S.ID, "check: all values and anchors OK")
