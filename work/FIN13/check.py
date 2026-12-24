import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import FIN13 as S
F = lambda M, r, n: M*((1+r)**n - 1)/r
assert round(1000*1.05**2, 2) == 1102.5 and round(F(1000, .05, 3), 2) == 3152.5
assert round(F(100, .005, 120), 2) == 16387.93 and round(F(100, .005, 120) - 12000, 2) == 4387.93
assert round(F(500, .01, 20), 2) == 11009.50 and round(F(1, .005, 48), 3) == 54.098 and round(20000/F(1, .005, 48), 2) == 369.70
assert round(F(250, .004, 72), 2) == 20811.96 and 72*250 == 18000
structure(S); print("FIN13 check: OK")
