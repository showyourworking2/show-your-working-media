"""FUN05: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import sqrt, simplify, expand, solve, symbols, Rational as R, diff
sys.path[:0] = [os.path.join(os.path.dirname(__file__), "../../engine"), os.path.join(os.path.dirname(__file__), "../../specs")]
import FUN05 as S
x, a = symbols("x a")
sol = lambda e: set(solve(e, x))
def tp(f):
    xs = solve(diff(f, x), x)[0]; return (xs, f.subs(x, xs))
# hook / back to hook
f = 2*(x + 1)*(x - 3)
assert sol(f) == {-1, 3} and f.subs(x, 0) == -6 and solve(a*(0 + 1)*(0 - 3) + 6, a) == [2]
assert expand(f) == 2*x**2 - 4*x - 6 and expand((x + 1)*(x - 3)).subs(x, 0) == -3
# three forms illustration: the same parabola
assert expand((x - 1)**2 - 4) == expand((x + 1)*(x - 3)) == x**2 - 2*x - 3
# example 1
f = (x - 2)**2 - 9
assert tp(f) == (2, -9) and f.subs(x, 0) == -5 and (-2)**2 == 4 and sol(f) == {5, -1}
# example 2
f = -(x - 1)*(x - 5)
assert sol(f) == {1, 5} and R(1 + 5, 2) == 3 and tp(f) == (3, 4) and -(2)*(-2) == 4 and f.subs(x, 0) == -5
assert expand(f).coeff(x, 2) == -1
# example 3
f = 2*x**2 - 8*x + 6
assert f.subs(x, 0) == 6 and R(8, 4) == 2 and tp(f) == (2, -2) and 2*4 - 16 + 6 == -2
assert expand(2*(x - 1)*(x - 3)) == f and sol(f) == {1, 3}
# mistakes
assert tp((x + 3)**2 - 1) == (-3, -1)
# exam
f = a*(x - 2)**2 + 5
assert solve(f.subs(x, 0) - 1, a) == [-1] and expand(f.subs(x, 0)) == 4*a + 5
g = -(x - 2)**2 + 5
assert tp(g) == (2, 5) and g.subs(x, 0) == 1 and sol(g) == {2 + sqrt(5), 2 - sqrt(5)}
# graph points sit on their curves
assert abs(-(2 + 5**0.5 - 2)**2 + 5) < 1e-9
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
print("FUN05 check: all values and anchors OK")
