"""EXP06: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import Rational as R, E, exp, log, limit, oo, symbols, solve, Eq, N, simplify, factor, S as SS
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import EXP06 as S
from common_checks import structure

n, x, t, u = symbols("n x t u")
import mpmath
def r(v, dp): return round(float(v if isinstance(v, mpmath.mpf) else N(v, 30)), dp)
import mpmath; mpmath.mp.dps = 40
def comp(k): return (1 + R(1, k)) ** k if k < 400 else mpmath.exp(k * mpmath.log1p(mpmath.mpf(1) / k))  # exact for small n

# hook: $1 at 100%, to the cent
assert comp(1) == 2
assert r(comp(12), 2) == 2.61 and r(comp(365), 2) == 2.71 and r(comp(365 * 24 * 3600), 2) == 2.72 and r(E, 2) == 2.72
# where e comes from: table to 3 dp
assert comp(1) == 2 and comp(2) == R(9, 4) == R(225, 100)
assert comp(2) == R(9, 4) == R(3, 2) ** 2
assert r(comp(12), 3) == 2.613 and r(comp(365), 3) == 2.715 and r(comp(10**6), 3) == 2.718
assert limit((1 + 1 / n) ** n, n, oo) == E and r(E, 3) == 2.718
# natural log facts
assert log(1) == 0 and log(E) == 1 and exp(0) == 1
assert simplify(exp(log(x)).subs(x, 7)) == 7 and simplify(log(exp(x))).subs(x, 3) == 3
# example 1
assert solve(Eq(exp(x), 5), x) == [log(5)] and r(log(5), 2) == 1.61 and r(exp(R(161, 100)), 0) == 5
# example 2
assert 11 + 1 == 12 and R(12, 3) == 4
sol = solve(Eq(3 * exp(2 * x) - 1, 11), x)
assert any(simplify(s - log(4) / 2) == 0 for s in sol) and r(log(4) / 2, 2) == 0.69
assert simplify(log(4) / 2 - log(2)) == 0 and solve(Eq(u**2, 4), u) == [-2, 2] and r(log(2), 2) == 0.69
# example 3
assert solve(Eq(log(x - 2), 3), x) == [exp(3) + 2] and r(exp(3) + 2, 2) == 22.09 and r(exp(3), 2) == 20.09 and exp(3) > 0
# back to the bank
assert solve(Eq(exp(t), 10), t) == [log(10)] and r(log(10), 2) == 2.30
# mistakes: wrong answers really differ
assert simplify(log(8) - log(3) - log(5)) != 0 and r(log(R(8, 3)), 2) != r(log(5), 2)
assert simplify(log(3) + 2 - (exp(3) + 2)) != 0
# exam
assert factor(u**2 - u - 6) == (u - 3) * (u + 2) and set(solve(u**2 - u - 6, u)) == {3, -2}
real = solve(Eq(exp(2 * x) - exp(x) - 6, 0), x, domain=SS.Reals)
assert log(3) in real and all(simplify(s - log(3)) == 0 or not s.is_real for s in real)
assert simplify(exp(2 * log(3))) == 9 and 9 - 3 - 6 == 0 and r(log(3), 2) == 1.10
# packaging
assert S.YT["title"].startswith("Euler's Number e")
assert "Next up: Solving equations with logarithms →" in S.SCENES[-1]["els"][-1][2]
assert S.SCENES[-1]["beats"][-1].endswith("the Show Your Working study guide for your course is linked below. See you in the next one.")
for sc in S.SCENES:
    for b in sc["beats"]: assert "Year" not in b
    if sc.get("layout") not in ("center", "cards", "mistakes"): assert len([e for e in sc["els"] if "qbox" not in e[2]]) <= 7, sc["label"]
structure(S)
print("EXP06 check: all values and anchors OK")
