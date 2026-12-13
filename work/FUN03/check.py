"""FUN03: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import sqrt, simplify, expand, factor, solve, symbols, Rational as R, nsimplify
sys.path[:0] = [os.path.join(os.path.dirname(__file__), "../../engine"), os.path.join(os.path.dirname(__file__), "../../specs")]
import FUN03 as S
x = symbols("x")
eq = lambda a, b: simplify(a - b) == 0
sol = lambda e: set(solve(e, x))
# hook: no integer pair multiplies to 4 and adds to -6
assert not any(p*q == 4 and p + q == -6 for p in range(-10, 11) for q in range(-10, 11))
# factorising
assert -4*3 == -12 and -4 + 3 == -1 and expand((x - 4)*(x + 3)) == x**2 - x - 12 and sol(x**2 - x - 12) == {4, -3}
# completing the square
assert R(-6, 2) == -3 and (-3)**2 == 9 and -4 + 9 == 5 and expand((x - 3)**2) == x**2 - 6*x + 9
assert sol(x**2 - 6*x + 4) == {3 + sqrt(5), 3 - sqrt(5)}
assert round(float(3 + sqrt(5)), 2) == 5.24 and round(float(3 - sqrt(5)), 2) == 0.76
# formula
a, b, c = 2, 3, -4
assert b**2 - 4*a*c == 41 and 3**2 == 9 and -4*2*(-4) == 32 and 2*a == 4
assert sol(2*x**2 + 3*x - 4) == {(-3 + sqrt(41))/4, (-3 - sqrt(41))/4}
assert round(float((-3 + sqrt(41))/4), 2) == 0.85 and round(float((-3 - sqrt(41))/4), 2) == -2.35
# mistakes
assert sol(x**2 - 5*x) == {0, 5}
assert (7 - 1)*(7 - 2) != 6 and expand((x - 1)*(x - 2) - 6) == x**2 - 3*x - 4 and expand((x - 4)*(x + 1)) == x**2 - 3*x - 4
assert sol((x - 1)*(x - 2) - 6) == {4, -1}
# exam
a, b, c = 2, -4, -3
assert a*c == -6 and not any(p*q == -6 and p + q == -4 for p in range(-10, 11) for q in range(-10, 11))
assert -b == 4 and b**2 == 16 and -4*a*c == 24 and b**2 - 4*a*c == 40 and sqrt(40) == 2*sqrt(10)
assert sol(2*x**2 - 4*x - 3) == {(2 + sqrt(10))/2, (2 - sqrt(10))/2}
assert eq((4 + 2*sqrt(10))/4, (2 + sqrt(10))/2)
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
print("FUN03 check: all values and anchors OK")
