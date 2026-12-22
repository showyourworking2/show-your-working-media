"""FUN17: recompute every value shown or spoken; check anchors/packaging."""
import sys, os
from sympy import symbols, sqrt, expand, simplify, Interval, oo, S as SS, solveset, Reals, imageset, Lambda, maximum, minimum, diff, solve, N
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import FUN17 as S
from common_checks import structure
x = symbols("x", real=True)
# idea
f = 2*x + 1; g = x**2
assert expand(f.subs(x, g)) == 2*x**2 + 1
assert expand(g.subs(x, f)) == expand((2*x + 1)**2) and expand(g.subs(x, f)) != 2*x**2 + 1
# example 1
domf = Interval(0, oo); domg = Interval(-1, 4); gx = x + 2
rang = imageset(Lambda(x, gx), domg)
assert rang == Interval(1, 6) and gx.subs(x, -1) == 1 and gx.subs(x, 4) == 6
assert rang.is_subset(domf)
assert sqrt(x).subs(x, gx) == sqrt(x + 2)
ranf = Interval(0, oo)
assert not ranf.is_subset(domg)
# mistake 2: formula alone would give x >= -2, but domain is [-1, 4]
assert solveset(x + 2 >= 0, x, Reals) == Interval(-2, oo) and domg != Interval(-2, oo)
# example 2
f2 = sqrt(x + 1); g2 = sqrt(3 - x)
d = solveset(x + 1 >= 0, x, Reals).intersect(solveset(3 - x >= 0, x, Reals))
assert d == Interval(-1, 3)
assert (f2 + g2).subs(x, 3) == 2 and f2.subs(x, 3) == 2 and g2.subs(x, 3) == 0
assert simplify((f2 * g2).subs(x, 1)) == 2 and f2.subs(x, 1) == sqrt(2) == g2.subs(x, 1)
# graphing a sum
s = f2 + g2
assert s.subs(x, -1) == 2 and f2.subs(x, -1) == 0 and g2.subs(x, -1) == 2
assert solve(diff(s, x), x) == [1] and simplify(s.subs(x, 1) - 2*sqrt(2)) == 0
assert round(float(2*sqrt(2)), 2) == 2.83
assert maximum(s, x, Interval(-1, 3)) == 2*sqrt(2) and minimum(s, x, Interval(-1, 3)) == 2
# hook
gh = x**2 - 9
rh = imageset(Lambda(x, gh), Reals)
assert rh == Interval(-9, oo) and not rh.is_subset(Interval(0, oo))
assert solveset(gh >= 0, x, Reals) == Interval(-oo, -3) | Interval(3, oo)
assert imageset(Lambda(x, gh), Interval(-oo, -3) | Interval(3, oo)).is_subset(Interval(0, oo))
# exam
ge = 3 - x**2
re_ = imageset(Lambda(x, ge), Reals)
assert re_ == Interval(-oo, 3) and not re_.is_subset(Interval(1, oo)) and ge.subs(x, 0) == 3
assert solveset(ge >= 1, x, Reals) == Interval(-sqrt(2), sqrt(2))
fg = sqrt(ge - 1)
assert simplify(fg - sqrt(2 - x**2)) == 0
assert fg.subs(x, 0) == sqrt(2) and fg.subs(x, sqrt(2)) == 0
assert imageset(Lambda(x, ge), Interval(-sqrt(2), sqrt(2))) == Interval(1, 3)
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
assert len(S.YT["title"]) <= 60 and len(S.THUMB["title_a"] + S.THUMB["title_b"]) <= 22
for k in ("title", "hook"): assert "<" not in S.YT[k] and ">" not in S.YT[k]
assert len(S.YT["chapters"]) == len(S.SCENES)
print("FUN17 check: all values and anchors OK")
