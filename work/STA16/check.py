"""STA16: recompute every value shown or spoken; check anchors/packaging."""
import sys, os, statistics as st
from sympy import Rational as R
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import STA16 as S
from common_checks import structure
mm = lambda d, n: [R(sum(d[i:i + n]), n) for i in range(len(d) - n + 1)]
def cen(d, n=4):
    m = mm(d, n); return [(a + b) / 2 for a, b in zip(m, m[1:])]
m = mm(S.SHOP, 4)
assert m[0] == 62 and m[1] == 61 and sum(S.SHOP[1:5]) == 244 and S.SHOP[:5] == [84, 52, 40, 72, 80]
c = cen(S.SHOP); assert c == [R(str(v)) for v in S.SHOP_C] and len(c) == 8 and c[0] == R("61.5") and c[-1] == R("54.5")
one = [R(84, 2), 52, 40, 72, R(80, 2)]; assert one[0] == 42 and one[4] == 40 and sum(one) == 246 and R(246, 4) == R("61.5")
assert mm(S.CAFE, 3) == S.CAFE3 and sum(S.CAFE[:3]) == 45 and sum(S.CAFE[1:4]) == 48
assert [st.median(S.MED[i:i + 3]) for i in range(5)] == S.MED3 == [4, 5, 6, 7, 7] and S.MED[2:5] == [4, 12, 6]
assert R(4 + 12 + 6, 3) > 6                                                     # mean pulled up
E = S.SNOW
assert sum(E) == 220 and mm(E, 5) == [44] and sum(E[:4]) == 180 and sum(E[1:]) == 190
assert mm(E, 4) == [45, R("47.5")] and cen(E) == [R("46.25")]
# spreadsheet: data from B2 (index 0). C3 beside value 2; C4 beside value 3
cell = lambda r: S.SHOP[r - 2]
av = lambda a, b: R(sum(cell(r) for r in range(a, b + 1)), b - a + 1)
assert av(2, 4) == mm(S.SHOP, 3)[0] and (av(2, 5) + av(3, 6)) / 2 == c[0]
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("STA16 check: all values and anchors OK")
