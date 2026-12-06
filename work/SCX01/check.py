"""SCX01: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import I, sqrt, expand, conjugate, simplify, symbols, solve, re, im, Rational as R, Eq
sys.path[:0] = [os.path.join(os.path.dirname(__file__), "../../engine"), os.path.join(os.path.dirname(__file__), "../../specs")]
import SCX01 as S
x, a, b = symbols("x a b", real=True)
# hook / back to hook
assert (-4)**2 - 4*1*13 == -36 and 16 - 52 == -36
assert sqrt(-36) == 6*I and expand((6*I)**2) == -36
assert set(solve(x**2 - 4*x + 13, x)) == set() and set(solve(symbols("w")**2 - 4*symbols("w") + 13)) == {2 + 3*I, 2 - 3*I}
assert simplify((4 + 6*I)/2) == 2 + 3*I and simplify((4 - 6*I)/2) == 2 - 3*I
assert min(t*t - 4*t + 13 for t in [R(k, 10) for k in range(-10, 51)]) == 9   # parabola above the axis (vertex 9)
# the idea
assert I**2 == -1 and I**1 == I and I**3 == -I and I**4 == 1 and sqrt(36)*sqrt(-1) == 6*I
# Cartesian form
z = 3 - 2*I; assert re(z) == 3 and im(z) == -2
# arithmetic
assert expand((3 + 2*I) + (1 - 5*I)) == 4 - 3*I
assert 3*1 == 3 and 3*(-5) == -15 and 2*(-5) == -10 and -15 + 2 == -13 and 3 + 10 == 13
assert expand((3 + 2*I)*(1 - 5*I)) == 13 - 13*I
assert -10*(-1) == 10
# conjugates and dividing
assert expand((a + b*I)*(a - b*I)) == a**2 + b**2 and conjugate(a + b*I) == a - b*I
top = expand((7 + 4*I)*(2 + I)); assert 7*2 == 14 and 7*1 == 7 and 4*2 == 8 and top == 10 + 15*I and 14 - 4 == 10
assert expand((2 - I)*(2 + I)) == 5 and 2**2 + 1**2 == 5
assert simplify((7 + 4*I)/(2 - I)) == 2 + 3*I and R(10, 5) == 2 and R(15, 5) == 3
# mistakes
assert 3 - 10 == -7                     # the wrong answer -7 - 13i
assert expand((3 + 2*I)*(1 - 5*I)) != -7 - 13*I and im(3 - 2*I) == -2
# exam
lhs = expand((a + b*I)*(2 - I)); assert re(lhs) == 2*a + b and im(lhs) == 2*b - a
sol = solve([Eq(2*a + b, 7), Eq(2*b - a, -1)], [a, b]); assert sol == {a: 3, b: 1}
assert expand(4*b + 2 + b - 7).subs(b, 1) == 0 and 2*1 + 1 == 3
assert expand((3 + I)*(2 - I)) == 7 - I and 6 + 1 == 7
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
print("SCX01 check: all values and anchors OK")
