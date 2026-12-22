"""STA05: recompute every value shown or spoken; check anchors/packaging."""
import sys, os, math, statistics as st
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import STA05 as S
from common_checks import structure
from sympy import symbols, solve, log, expand, N
close = lambda a, b, d=3: abs(float(a) - b) < 0.5 * 10**-d
def quart(d):
    d = sorted(d); n = len(d)
    return (st.median(d[:n//2]), st.median(d), st.median(d[(n+1)//2:]))
def f(d):
    q1, m, q3 = quart(d); i = q3 - q1; lo, hi = q1-1.5*i, q3+1.5*i
    inside = [v for v in d if lo <= v <= hi]
    return (min(inside), q1, m, q3, max(inside)), (lo, hi), [v for v in d if v < lo or v > hi]
assert f(S.D) == ((12,15,19,24,26), (1.5,37.5), [45])
assert f(S.D1) == ((3,7,10,14,18), (-3.5,24.5), [])
assert f(S.EX) == ((2,12,16,20,22), (0,32), [35])
assert 50-30 == 20 and 50-35 > 35-30
structure(S)
print("STA05 check: all values and anchors OK")
