"""TRG02: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import pi, Rational as R, sin, cos, tan, sqrt, simplify, zoo, nsimplify
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import TRG02 as S
from common_checks import structure
eq = lambda a, b: simplify(a - b) == 0
def quad(t):
    c, s = cos(t), sin(t)
    return {(True, True): 1, (False, True): 2, (False, False): 3, (True, False): 4}[(bool(c > 0), bool(s > 0))]
# hook
assert eq(cos(5 * pi / 4), -sqrt(2) / 2) and round(float(cos(5 * pi / 4)), 4) == -0.7071
# exact value table + root pattern
angles = [0, pi / 6, pi / 4, pi / 3, pi / 2]
assert [sin(a) for a in angles] == [sqrt(k) / 2 for k in range(5)]
assert [sin(a) for a in angles] == [0, R(1, 2), sqrt(2) / 2, sqrt(3) / 2, 1]
assert [cos(a) for a in angles] == [1, sqrt(3) / 2, sqrt(2) / 2, R(1, 2), 0] == [sin(a) for a in angles][::-1]
assert [tan(a) for a in angles[:4]] == [0, sqrt(3) / 3, 1, sqrt(3)] and eq(1 / sqrt(3), sqrt(3) / 3) and tan(pi / 2) == zoo
# ASTC signs
for q, t in ((1, pi / 4), (2, 3 * pi / 4), (3, 5 * pi / 4), (4, 7 * pi / 4)):
    assert quad(t) == q
    pos = {f.__name__ for f in (sin, cos, tan) if f(t) > 0}
    assert pos == {1: {"sin", "cos", "tan"}, 2: {"sin"}, 3: {"tan"}, 4: {"cos"}}[q], (q, pos)
# example 1
assert eq(5 * pi / 6, pi - pi / 6) and quad(5 * pi / 6) == 2 and sin(5 * pi / 6) == R(1, 2)
# example 2
assert eq(5 * pi / 3, 2 * pi - pi / 3) and quad(5 * pi / 3) == 4 and tan(pi / 3) == sqrt(3) and tan(5 * pi / 3) == -sqrt(3)
# back to hook
assert eq(5 * pi / 4, pi + pi / 4) and quad(5 * pi / 4) == 3 and cos(pi / 4) == sqrt(2) / 2
# mistakes
assert quad(2 * pi / 3) == 2 and cos(2 * pi / 3) == -R(1, 2) and sin(pi / 3) == sqrt(3) / 2 and sin(pi / 6) == R(1, 2)
assert sin(pi / 3) > sin(pi / 6)
# exam
assert eq(7 * pi / 6, pi + pi / 6) and quad(7 * pi / 6) == 3 and sin(7 * pi / 6) == -R(1, 2)
assert eq(11 * pi / 6, 2 * pi - pi / 6) and quad(11 * pi / 6) == 4 and cos(11 * pi / 6) == sqrt(3) / 2
tot = sin(7 * pi / 6) + cos(11 * pi / 6)
assert eq(tot, (sqrt(3) - 1) / 2) and round(float(sqrt(3)), 2) == 1.73 and round(float(tot), 2) == 0.37
structure(S)
print("TRG02 check: all values and anchors OK")
