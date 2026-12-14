"""FUN06: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import symbols, expand, solve, sqrt, Interval, Union, oo, S as SS, Rational, solve_univariate_inequality, factor, diff, limit, Symbol
from sympy.calculus.util import continuous_domain, function_range
sys.path[:0] = [os.path.join(os.path.dirname(__file__), "../../engine"), os.path.join(os.path.dirname(__file__), "../../specs")]
import FUN06 as S
x = Symbol("x", real=True); a = symbols("a")
R = SS.Reals
# hook / back to hook: sqrt(x-3)/(x-5)
assert continuous_domain(sqrt(x - 3)/(x - 5), x, R) == Union(Interval(3, 5, False, True), Interval.open(5, oo))
# vertical line test: circle at x = 1
y = symbols("y")
assert sorted(solve(1 + y**2 - 4, y)) == [-sqrt(3), sqrt(3)]
# example 1
f = lambda t: t**2 - 3*t
assert f(2) == 4 - 6 == -2
assert expand(f(a + 1)) == a**2 - a - 2 and expand((a + 1)**2) == a**2 + 2*a + 1
assert expand((x - 5)*(x + 2)) == x**2 - 3*x - 10 and sorted(solve(f(x) - 10, x)) == [-2, 5]
# example 2
assert continuous_domain(1/(x + 2), x, R) == Union(Interval.open(-oo, -2), Interval.open(-2, oo))
assert continuous_domain(sqrt(6 - 2*x), x, R) == Interval(-oo, 3)
assert function_range(sqrt(6 - 2*x), x, Interval(-oo, 3)) == Interval(0, oo)
# example 3
g = x**2 - 2*x - 3
assert solve(diff(g, x), x) == [1] and g.subs(x, 1) == 1 - 2 - 3 == -4
assert g.subs(x, -2) == 4 + 4 - 3 == 5 and g.subs(x, 3) == 9 - 6 - 3 == 0
assert function_range(g, x, Interval(-2, 3)) == Interval(-4, 5)
# mistakes
assert continuous_domain(1/sqrt(x - 3), x, R) == Interval.open(3, oo)
# exam
F = 1/sqrt(4 - x**2)
assert continuous_domain(F, x, R) == Interval.open(-2, 2)
assert function_range(sqrt(4 - x**2), x, Interval.open(-2, 2)) == Interval(0, 2, True, False)
assert function_range(F, x, Interval.open(-2, 2)) == Interval(Rational(1, 2), oo) and F.subs(x, 0) == Rational(1, 2)
assert limit(F, x, 2, "-") == oo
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
