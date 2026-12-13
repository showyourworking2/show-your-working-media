"""FUN11: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from itertools import combinations
from sympy import binomial, factorial, expand, symbols, Poly, simplify, Rational as R
sys.path[:0] = [os.path.join(os.path.dirname(__file__), "../../engine"), os.path.join(os.path.dirname(__file__), "../../specs")]
import FUN11 as S
x, k = symbols("x k")
# hook / back to hook
assert Poly(expand((2*x + 1)**5), x).coeff_monomial(x**3) == 80
assert 5 - 2 == 3 and binomial(5, 2) == 10 and expand((2*x)**3) == 8*x**3 and 10*8 == 80
# combinations
assert len(list(combinations("ABCD", 2))) == 6 == binomial(4, 2)
assert factorial(4) == 24 == 4*3*2*1 and factorial(4) / (factorial(2)*factorial(2)) == 6
# Pascal
rows = [[binomial(n, r) for r in range(n + 1)] for n in range(6)]
assert rows[2] == [1, 2, 1] and rows[3] == [1, 3, 3, 1] and rows[4] == [1, 4, 6, 4, 1] and rows[5] == [1, 5, 10, 10, 5, 1]
assert 1 + 1 == 2 and 1 + 2 == 3 and 3 + 3 == 6
# example 1
assert expand((x + 2)**3) == x**3 + 6*x**2 + 12*x + 8 == expand(x**3 + 3*x**2*2 + 3*x*2**2 + 2**3)
# example 2
assert expand((2*x - 1)**4) == 16*x**4 - 32*x**3 + 24*x**2 - 8*x + 1
assert 4*(2*x)**3*(-1) == -32*x**3 and expand(6*(2*x)**2*(-1)**2) == 24*x**2 and 4*(2*x)*(-1)**3 == -8*x and (-1)**4 == 1
# mistakes
assert (2*x)**3 == 8*x**3 != 2*x**3
# exam
e = expand((x**2 + 2/x)**6)
assert e.as_independent(x)[0] == 240
assert simplify((x**2)**(6 - 4)*(2/x)**4 - 16) == 0 and 2*(6 - 4) - 4 == 0 and 12 - 3*4 == 0
assert binomial(6, 4) == 15 and 2**4 == 16 and 15*16 == 240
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
print("FUN11 check: all values and anchors OK")
