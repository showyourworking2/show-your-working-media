"""ALG01: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import Rational as R, symbols, solve, Eq, sqrt, simplify
sys.path[:0] = [os.path.join(os.path.dirname(__file__), "../../engine"), os.path.join(os.path.dirname(__file__), "../../specs")]
import ALG01 as S
x, y, v, u, a, t, C, h, E, m = symbols("x y v u a t C h E m", positive=True)
# idea
assert solve(Eq(y, 3*x + 5), x) == [(y - 5) / 3]
# hook / back to hook
assert solve(Eq(v, u + a*t), t) == [(v - u) / a]
tv = ((v - u) / a).subs({v: 25, u: 7, a: 4}); assert tv == R(9, 2) and 25 - 7 == 18 and 7 + 4 * R(9, 2) == 25
# example 1
s = 12*3 + R(1, 2)*R("-9.8")*3**2
assert 12*3 == 36 and 3**2 == 9 and R(1, 2)*R("-9.8")*9 == R("-44.1") and s == R("-8.1")
# example 2 table
assert [45 + 30*k for k in range(5)] == [45, 75, 105, 135, 165]
# example 3
assert solve(Eq(C, 45 + 30*h), h) == [(C - 45) / 30]
assert 210 - 45 == 165 and R(165, 30) == R(11, 2)
# mistakes
assert R(25, 4) - 7 == R(-3, 4) and R(-3, 4) != R(9, 2)
xv = -3; assert -(3**2) + 2*xv == -15 and xv**2 + 2*xv == 3 and xv**2 == 9 and 2*xv == -6
# exam
sol = solve(Eq(E, R(1, 2)*m*v**2), v); assert sol == [sqrt(2)*sqrt(E)/sqrt(m)] or simplify(sol[0] - sqrt(2*E/m)) == 0
assert 2*225 == 450 and R(450, 8) == R("56.25") and sqrt(R("56.25")) == R(15, 2)
assert R(1, 2) * 8 * R(15, 2)**2 == 225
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
print("ALG01 check: all values and anchors OK")
