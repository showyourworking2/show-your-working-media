"""FUN13: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import Symbol, symbols, sqrt, solve, Rational, Interval, S as SS, limit, oo, Union, solveset, FiniteSet
from sympy.calculus.util import continuous_domain, function_range
sys.path[:0] = [os.path.join(os.path.dirname(__file__), "../../engine"), os.path.join(os.path.dirname(__file__), "../../specs")]
import FUN13 as S
x = Symbol("x", real=True); R = SS.Reals
assert S.THUMB["title_a"] + S.THUMB["title_b"] == "SKETCHINGHYPERBOLAS"
# power functions
assert (x**2).subs(x, -1) == 1 and (x**4).subs(x, -1) == 1 and (x**3).subs(x, -1) == -1
assert continuous_domain(sqrt(x), x, R) == Interval(0, oo) and sqrt(4) == 2
# hyperbola / truncus asymptotes
assert limit(1/x, x, oo) == 0 and continuous_domain(1/x, x, R) == Union(Interval.open(-oo, 0), Interval.open(0, oo))
assert function_range(1/x**2, x, Interval.open(0, oo)) == Interval.open(0, oo)
assert limit(1/(x - 2) + 1, x, oo) == 1 and limit(1/(x - 2) + 1, x, 2, "+") == oo
# example 1
T = 1/(x + 2)**2 - 1
assert limit(T, x, oo) == -1 and limit(T, x, -2) == oo and T.subs(x, 0) == Rational(1, 4) - 1 == Rational(-3, 4)
assert solveset(T, x, R) == FiniteSet(-3, -1)
assert function_range(T, x, Interval.open(-2, oo)) == Interval.open(-1, oo) and function_range(T, x, Interval.open(-oo, -2)) == Interval.open(-1, oo)
# example 2
Q = 2*sqrt(x - 1) - 4
assert continuous_domain(Q, x, R) == Interval(1, oo) and Q.subs(x, 1) == -4 and solveset(Q, x, R) == FiniteSet(5)
assert function_range(Q, x, Interval(1, oo)) == Interval(-4, oo)
# hook / back to hook
H = 2/(x - 1) + 3
assert limit(H, x, oo) == 3 and limit(H, x, 1, "+") == oo and limit(H, x, 1, "-") == -oo
assert H.subs(x, 0) == 1 and solveset(H, x, R) == FiniteSet(Rational(1, 3)) and solve(2/(x - 1) + 3, x) == [Rational(1, 3)]
assert 1 - Rational(2, 3) == Rational(1, 3)
# inverse proportion
v = symbols("v", positive=True)
assert (120/v).subs(v, 60) == 2 and (120/v).subs(v, 80) == Rational(3, 2) and (120/(2*v))/(120/v) == Rational(1, 2)
# exam
a, b, c = symbols("a b c")
assert solve(-b + 2, b) == [2] and solve(Rational(3) - (a/(0 + 2) + 1), a) == [4]
E2 = 4/(x + 2) + 1
assert limit(E2, x, oo) == 1 and limit(E2, x, -2, "+") == oo and E2.subs(x, 0) == 3 and solveset(E2, x, R) == FiniteSet(-6)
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
