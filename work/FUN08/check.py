"""FUN08: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import symbols, expand, Poly, LT, degree, roots, diff, solve, Rational, limit, oo, factor
sys.path[:0] = [os.path.join(os.path.dirname(__file__), "../../engine"), os.path.join(os.path.dirname(__file__), "../../specs")]
import FUN08 as S
x, a = symbols("x a")
def mult(p):  # {root: multiplicity}
    return roots(Poly(p, x))
def ends(p):  # (sign as x->-oo, sign as x->+oo)
    return (limit(p, x, -oo), limit(p, x, oo))
# hook / back to hook
h = (x + 1)*(x - 2)**2
assert expand(h) == x**3 - 3*x**2 + 4 and LT(expand(h)) == x**3
assert mult(h) == {-1: 1, 2: 2} and h.subs(x, 0) == 4 and (-2)**2 == 4
assert ends(h) == (-oo, oo) and diff(h, x).subs(x, 0) == 0  # hump at (0, 4)
# idea
P = 2*x**3 - x**2 + 6*x - 3
assert expand((2*x - 1)*(x**2 + 3)) == P and degree(P) == 3 and Poly(P).LC() == 2 and P.subs(x, 0) == -3
assert 2*x*x**2 == 2*x**3 and (-1)*3 == -3
# end behaviour cards
assert ends(x**3 - 3*x) == (-oo, oo) and ends(-x**3 + 3*x) == (oo, -oo) and ends(x**4 - 4*x**2) == (oo, oo) and ends(-x**4) == (-oo, -oo)
# repeated roots cards: cut / touch / flat crossing
for k, cross in ((1, True), (2, False), (3, True)):
    f = (x - 1)**k
    assert (f.subs(x, Rational(1, 2)) * f.subs(x, Rational(3, 2)) < 0) == cross
assert diff((x - 1)**3, x).subs(x, 1) == 0 and diff((x - 1)**3, x, 2).subs(x, 1) == 0
# example 1
e1 = (x + 2)*(x - 1)*(x - 3)
assert LT(expand(e1)) == x**3 and mult(e1) == {-2: 1, 1: 1, 3: 1} and e1.subs(x, 0) == 6 and 2*(-1)*(-3) == 6
assert diff(e1, x).subs(x, 0) < 0  # going down through (0, 6) after the hump
assert e1.subs(x, 2) < 0          # dips below between 1 and 3
# example 2
e2 = -(x - 1)**2*(x + 2)*(x - 3)
assert LT(expand(e2)) == -x**4 and ends(e2) == (-oo, -oo) and mult(e2) == {1: 2, -2: 1, 3: 1}
assert e2.subs(x, 0) == 6 and (0 - 1)**2 == 1 and -1*1*2*(-3) == 6
assert diff(e2, x).subs(x, 0) < 0 and e2.subs(x, 2) > 0 and e2.subs(x, Rational(-1, 2)) > 0  # touches from above at 1
mx = max(float(e2.subs(x, r)) for r in solve(diff(e2, x), x) if r.is_real); assert mx < 18
# mistakes
assert solve(x + 2, x) == [-2]
m2 = 3 + x**2 - x**3
assert Poly(m2, x).LC() == -1 and ends(m2) == (oo, -oo)
# exam
y = a*(x + 1)*(x - 3)**2
sol = solve(y.subs(x, 0) - 18, a); assert sol == [2] and y.subs(x, 0) == 9*a and (-3)**2 == 9
ans = 2*(x + 1)*(x - 3)**2
assert mult(ans) == {-1: 1, 3: 2} and ans.subs(x, 0) == 18 and 2*1*9 == 18 and Poly(ans, x).LC() == 2 and ends(ans) == (-oo, oo)
assert max(float(ans.subs(x, r)) for r in solve(diff(ans, x), x)) < 24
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
print("FUN08 check: all values and anchors OK")
