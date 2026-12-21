"""FIN10: recompute every value shown or spoken; check anchors/packaging."""
import sys, os
from sympy import Rational as R, symbols, real_root, solveset, S as SS
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import FIN10 as S
from common_checks import structure
D = lambda x: R(str(x))
v = lambda c, r, n: c * (1 - D(r)) ** n
assert [v(40000, .2, k) for k in (1, 2, 3)] == [32000, 25600, 20480]
assert [v(40000, .2, k) - v(40000, .2, k + 1) for k in (0, 1, 2)] == [8000, 6400, 5120]
assert v(40000, .2, 5) == D("13107.2") and 40000 - v(40000, .2, 5) == D("26892.8")
assert 40000 * D(.2) ** 5 == D("12.8")
assert v(2400, .35, 2) == 1014 and v(2400, .35, 3) == D("659.1") and D("0.35") * 1014 == D("354.9") == 1014 - D("659.1")
assert D(.15) * 60000 == 9000
rb = [v(60000, .2, k) for k in range(7)]; fr = [60000 - 9000 * k for k in range(7)]
assert all(abs(float(a) - b) < 1e-6 for a, b in zip(rb, S.RB)) and fr == S.FR
assert (rb[3], fr[3]) == (30720, 33000) and (rb[4], fr[4]) == (24576, 24000)
assert all(rb[k] < fr[k] for k in (1, 2, 3)) and all(rb[k] > fr[k] for k in (4, 5, 6)) and min(fr) > 0
assert v(60000, .2, 0) - v(60000, .2, 1) == 12000 and 6 < R(60000, 9000) < 7
assert 32000 * D(.25) == 8000
assert R(36450, 50000) == D("0.729") and real_root(D("0.729"), 3) == D(.9)
assert round(v(50000, .1, 6)) == 26572 and round(v(50000, .1, 7)) == 23915
assert v(50000, .1, 6) > 25000 > v(50000, .1, 7)
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("FIN10 check: all values and anchors OK")
