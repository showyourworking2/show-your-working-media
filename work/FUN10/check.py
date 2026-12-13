"""FUN10: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import symbols, expand, Poly, roots, solve, Rational, factor, diff, nsolve, real_roots, divisors, limit, oo, N
sys.path[:0] = [os.path.join(os.path.dirname(__file__), "../../engine"), os.path.join(os.path.dirname(__file__), "../../specs")]
import FUN10 as S
x, u, b = symbols("x u b")
sols = lambda p: sorted(solve(p, x))
# hook / back to hook
H = x**3 - 4*x**2 + x + 6
assert H.subs(x, 1) == 1 - 4 + 1 + 6 == 4 and H.subs(x, -1) == -1 - 4 - 1 + 6 == 0
assert divisors(6) == [1, 2, 3, 6]
q = expand((x + 1)*(x**2 + b*x + 6))
assert Poly(q, x).coeff_monomial(x**2) == b + 1 and solve(b + 1 + 4, b) == [-5]
assert expand((x + 1)*(x**2 - 5*x + 6)) == H and expand((x - 2)*(x - 3)) == x**2 - 5*x + 6 and sols(H) == [-1, 2, 3]
# grouping doesn't work: x^2(x - 4) + (x + 6)
assert expand(x**2*(x - 4) + (x + 6)) == H
# null factor law example
assert sols((x - 4)*(x + 1)*(2*x - 3)) == [-1, Rational(3, 2), 4]
# example 1
E1 = x**3 - 5*x**2 + 6*x
assert expand(x*(x**2 - 5*x + 6)) == E1 and (-2)*(-3) == 6 and (-2) + (-3) == -5 and sols(E1) == [0, 2, 3]
# example 2
E2 = x**3 + 2*x**2 - 9*x - 18
assert expand(x**2*(x + 2) - 9*(x + 2)) == E2 and expand((x + 2)*(x - 3)*(x + 3)) == E2 and sols(E2) == [-3, -2, 3]
# example 3
E3 = x**4 - 5*x**2 + 4
assert solve(u**2 - 5*u + 4, u) == [1, 4] and expand((u - 1)*(u - 4)) == u**2 - 5*u + 4 and sols(E3) == [-2, -1, 1, 2]
assert min(float(E3.subs(x, r)) for r in solve(diff(E3, x), x)) > -3
# sketch: positive cubic, intercepts, y intercept, up through 6 then a hump
assert Poly(H, x).LC() == 1 and H.subs(x, 0) == 6 and diff(H, x).subs(x, 0) > 0 and H.subs(x, Rational(5, 2)) < 0
assert limit(H, x, -oo) == -oo and limit(H, x, oo) == oo and H.subs(x, 4) <= 10
# technology
T = x**3 - 3*x + 1
assert T.subs(x, 1) == -1 and T.subs(x, -1) == 3 and not any(r.is_integer for r in solve(T, x) if r.is_real)
assert all(not r.is_rational for r in real_roots(T))
assert [round(float(N(r)), 2) for r in real_roots(T)] == [-1.88, 0.35, 1.53]
# mistakes
assert sols(x**2 - 5*x + 6) == [2, 3] and sols(E1) == [0, 2, 3] and sols(x**2 - 4) == [-2, 2]
# exam
X = 2*x**3 - 3*x**2 - 3*x + 2
assert X.subs(x, 1) == 2 - 3 - 3 + 2 == -2 and X.subs(x, -1) == -2 - 3 + 3 + 2 == 0 and divisors(2) == [1, 2]
q = expand((x + 1)*(2*x**2 + b*x + 2))
assert Poly(q, x).coeff_monomial(x**2) == b + 2 and solve(b + 2 + 3, b) == [-5]
assert Poly(q.subs(b, -5), x).coeff_monomial(x) == -3 and expand(q.subs(b, -5)) == X
assert expand((2*x - 1)*(x - 2)) == 2*x**2 - 5*x + 2 and sols(X) == [-1, Rational(1, 2), 2]
assert X.subs(x, 2) == 16 - 12 - 6 + 2 == 0
assert all(abs(float(X.subs(x, r))) < 4 for r in solve(diff(X, x), x))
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
print("FUN10 check: all values and anchors OK")
