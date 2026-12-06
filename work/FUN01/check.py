"""FUN01: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import Rational as R, symbols, simplify, powsimp, cbrt, sqrt, root, Integer, nsimplify
sys.path[:0] = [os.path.join(os.path.dirname(__file__), "../../engine"), os.path.join(os.path.dirname(__file__), "../../specs")]
import FUN01 as S
x, y = symbols("x y", positive=True)
a = symbols("a", positive=True)
# hook / back to hook
assert Integer(8)**R(-2, 3) == R(1, 4) and cbrt(8) == 2 and 2**2 == 4 and Integer(8)**R(2, 3) == 4
# laws
assert 2**3 * 2**2 == 2**5 == 32
assert simplify(a**3 / a**3) == 1 and simplify(a**2 / a**5) == a**-3 and (sqrt(a))**2 == a and a**R(1, 2) == sqrt(a)
# example 1
assert (2*x**3*y**2)**3 == 8*x**9*y**6 and 2**3 == 8
assert simplify((2*x**3*y**2)**3 / (4*x**5*y)) == 2*x**4*y**5
# example 2
e = x**2 * sqrt(x) / cbrt(x); assert simplify(e - x**R(13, 6)) == 0
assert R(5, 2) - R(1, 3) == R(13, 6) and R(5, 2) == R(15, 6) and R(1, 3) == R(2, 6) and 2 + R(1, 2) == R(5, 2)
# example 3
assert 3 * 5 == 15 and 4 + (-7) == -3
assert R(3 * 10**4) * R(5, 10**7) == R(15, 1000) == R(15, 10) * R(1, 100)
# mistakes
assert 2**3 * 2**4 == 2**7 == 128 and 4**7 != 128
assert simplify(3 * x**-2 - 3 / x**2) == 0 and simplify(3 * x**-2 - 1 / (3 * x**2)) != 0
# exam
assert Integer(27)**R(2, 3) == 9 and cbrt(27) == 3
assert 6 * R(2, 3) == 4 and -3 * R(2, 3) == -2
ex = (27 * x**6 * y**-3)**R(2, 3); assert simplify(ex - 9 * x**4 / y**2) == 0
assert ex.subs({x: 2, y: 3}) == 16 and 2**4 == 16 and 3**2 == 9 and R(9 * 16, 9) == 16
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
print("FUN01 check: all values and anchors OK")
