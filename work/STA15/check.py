"""STA15: recompute every value shown or spoken; check anchors/packaging."""
import sys, os
from sympy import Rational as R
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import STA15 as S
from common_checks import structure
yrs = lambda d: [d[i:i + 4] for i in range(0, 12, 4)]
mean = lambda d: R(sum(d), len(d))
Y = yrs(S.SHOP)
assert Y[2][2] == 32 and Y[2][3] == 64 == 2 * Y[2][2]                         # hook: doubled
assert [y[3] for y in Y] == [72, 68, 64]                                       # Q4 vs Q4
assert all(Y[k + 1][q] - Y[k][q] == -4 for k in (0, 1) for q in range(4))      # -$4000 every quarter, each year
assert all(y[3] > y[2] for y in Y) and all(max(y) == y[0] for y in Y)          # rises Q3 to Q4 yearly; peak Q1
assert all(76 - x == S.SHOP[x - 1] for x in (4, 8, 12))                        # maroon guide line
assert mean(Y[0]) > mean(Y[1]) > mean(Y[2])
L = dict(zip(range(2015, 2025), S.LIB))
assert len(S.LIB) == 10 and L[2015] == 20 and L[2024] == 34 and L[2020] == 12 and L[2019] == 27 and L[2021] == 29
r = [v for k, v in L.items() if k != 2020]; assert r == sorted(r)
assert all(abs(v - 40) <= 2 for v in S.BUS[:6]) and all(abs(v - 60) <= 2 for v in S.BUS[6:]) and S.BUS[6] == 60
E = yrs(S.ELEC)
assert [y[2] for y in E] == [12, 13, 14] and [y[0] for y in E] == [5, 6, 7] and [y[3] for y in E] == [7, 8, 9]
assert all(max(y) == y[2] and min(y) == y[0] and y[3] < y[2] for y in E)
assert "1200 → 1300 → 1400" in str(S.SCENES[8]["els"]) and "700 → 800 → 900" in str(S.SCENES[8]["els"])
assert [mean(y) for y in E] == [8, 9, 10]
assert S.T_SEAS[:4] == S.T_SEAS[4:8] == S.T_SEAS[8:]
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("STA15 check: all values and anchors OK")
