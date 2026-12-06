"""CAL01: recompute every value shown or spoken, and check anchors."""
import sys, os
from sympy import symbols, Rational as R, diff, limit, Eq, solve
sys.path[:0] = [os.path.join(os.path.dirname(__file__), "../../engine"), os.path.join(os.path.dirname(__file__), "../../specs")]
import CAL01 as S
t, x = symbols("t x")
h = 20*t - 5*t**2
assert h.subs(t, 1) == 15 and h.subs(t, 2) == 20
avg = lambda f, v, a, b: (f.subs(v, b) - f.subs(v, a)) / (b - a)
assert avg(h, t, 1, 2) == 5
assert avg(h, t, 1, R(11, 10)) == R(19, 2)
assert avg(h, t, 1, R(101, 100)) == R(995, 100)
assert avg(h, t, 1, R(1001, 1000)) == R(9995, 1000)
assert limit(avg(h, t, 1, 1 + symbols('d')), symbols('d'), 0) == 10 and diff(h, t).subs(t, 1) == 10
assert h.subs(t, R(11,10)) == R(1595,100) and R(22) - R(605,100) == R(1595,100) and R(95,100)/R(1,10) == R(19,2)
assert 40 - 20 == 20 and 20 - 5 == 15
# tangent drawn y = 10t + 5 through (1, 15)
assert 10*1 + 5 == 15
# Example 1 table
V = {0: 400, 5: 340, 10: 300, 15: 280}
assert V[10] - V[0] == -100 and R(V[10] - V[0], 10 - 0) == -10
assert R(300 - 400, 0 - 10) == 10   # the wrong-sign mistake
# Example 2
f = x**2 + 3*x
assert f.subs(x, 4) == 28 and f.subs(x, 1) == 4 and avg(f, x, 1, 4) == 8
assert 8*1 - 4 == 4 and 8*4 - 4 == 28          # secant line drawn
# Idea graph: x²/2 + 1, secant 2.5x − 1 through (1,1.5), (4,9)
g = x**2/2 + 1
assert g.subs(x, 1) == R(3, 2) and g.subs(x, 4) == 9 and avg(g, x, 1, 4) == R(5, 2) and R(5, 2)*1 - 1 == R(3, 2)
# Cards: x², secant through 0.5, 2.5 slope 3, line 3x − 1.25; tangent at 1.5 slope 3, line 3x − 2.25
q = x**2
assert avg(q, x, R(1, 2), R(5, 2)) == 3 and 3*R(1, 2) - R(5, 4) == R(1, 4)
assert diff(q, x).subs(x, R(3, 2)) == 3 and 3*R(3, 2) - R(9, 4) == R(9, 4)
# Exam question
xp = t**3 - 6*t
assert xp.subs(t, 3) == 9 and xp.subs(t, 1) == -5 and avg(xp, t, 1, 3) == 7
assert xp.subs(t, 2) == -4 and diff(xp, t).subs(t, 2) == 6
tan = 6*(t - 2) - 4
assert tan.subs(t, 3) == 2 and tan.expand() == 6*t - 16
assert R(2 - (-4), 3 - 2) == 6
# anchors
for si, sc in enumerate(S.SCENES):
    for (bi, kind, html, at, extra) in sc["els"]:
        assert bi < len(sc["beats"]), (si, bi)
        if at: assert at in sc["beats"][bi], (si, bi, at)
    if sc.get("right"): assert sc["right_at"] in sc["beats"][sc["right_beat"]], si
for (si, _) in S.YT["problems"]: assert si < len(S.SCENES)
assert len(S.YT["chapters"]) == len(S.SCENES)
assert len(S.YT["title"]) <= 60, len(S.YT["title"])
assert "<" not in S.YT["hook"] and ">" not in S.YT["hook"]
assert len(S.THUMB["title_a"] + S.THUMB["title_b"]) <= 22
print("CAL01 check: all values and anchors OK")
