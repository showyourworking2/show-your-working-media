"""FUN14: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import Symbol, symbols, expand, sqrt, solve, Interval, S as SS, simplify
from sympy.calculus.util import continuous_domain, function_range
sys.path[:0] = [os.path.join(os.path.dirname(__file__), "../../engine"), os.path.join(os.path.dirname(__file__), "../../specs")]
import FUN14 as S
x = Symbol("x", real=True); y = Symbol("y", real=True); R = SS.Reals
def centre_radius(expr):
    """expr = 0 with x², y² coefficients 1 → (h, k, r²)."""
    p = expand(expr); D = p.coeff(x, 1); E = p.coeff(y, 1); F = p.subs({x: 0, y: 0})
    return (-D/2, -E/2, (D/2)**2 + (E/2)**2 - F)
# example 1
assert centre_radius((x + 1)**2 + (y - 4)**2 - 9) == (-1, 4, 9) and sqrt(9) == 3
assert expand((x - 2)**2 + (y - (-5))**2 - 4**2) == expand((x - 2)**2 + (y + 5)**2 - 16)
# hook / example 2
H = x**2 + y**2 - 6*x + 4*y - 12
assert (-6/SS(2))**2 == 9 and (4/SS(2))**2 == 4 and 12 + 9 + 4 == 25
assert expand((x - 3)**2 + (y + 2)**2 - 25) == H and centre_radius(H) == (3, -2, 25) and sqrt(25) == 5
# semicircles
top = sqrt(9 - x**2)
assert continuous_domain(top, x, R) == Interval(-3, 3)
assert function_range(top, x, Interval(-3, 3)) == Interval(0, 3) and function_range(-top, x, Interval(-3, 3)) == Interval(-3, 0)
assert sorted(solve(x**2 + y**2 - 9, y), key=str) == sorted([sqrt(9 - x**2), -sqrt(9 - x**2)], key=str)
# example 3
E3 = sqrt(9 - (x - 1)**2) + 2
assert continuous_domain(E3, x, R) == Interval(-2, 4) and function_range(E3, x, Interval(-2, 4)) == Interval(2, 5)
assert 1 - 3 == -2 and 1 + 3 == 4 and 2 + 3 == 5
# mistakes: same circle as the hook
assert centre_radius(H)[:2] == (3, -2)
# exam
X = x**2 + y**2 + 8*x - 2*y - 8
assert (8/SS(2))**2 == 16 and (-2/SS(2))**2 == 1 and 8 + 16 + 1 == 25
assert expand((x + 4)**2 + (y - 1)**2 - 25) == X and centre_radius(X) == (-4, 1, 25)
assert (0 + 4)**2 == 16 and (4 - 1)**2 == 9 and X.subs({x: 0, y: 4}) == 0
# graph helper draws real circles
for (h, k, r) in [(-1, 4, 3), (3, -2, 5), (-4, 1, 5), (0, 0, 3)]:
    up, dn = S.circ(h, k, r, "ink")
    assert abs(up[0](h) - (k + r)) < 1e-9 and abs(dn[0](h) - (k - r)) < 1e-9 and up[0](h + r + 0.1) is None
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
