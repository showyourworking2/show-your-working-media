"""STA04: recompute every value shown or spoken; check anchors/packaging."""
import sys, os, math, statistics as st
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import STA04 as S
from common_checks import structure
from sympy import symbols, solve, log, expand, N
close = lambda a, b, d=3: abs(float(a) - b) < 0.5 * 10**-d
def quart(d):
    d = sorted(d); n = len(d)
    return (st.median(d[:n//2]), st.median(d), st.median(d[(n+1)//2:]))
assert sum(S.PAY) == 500 and st.mean(S.PAY) == 100 and st.median(S.PAY) == 58
assert sum(1 for p in S.PAY if p <= 60) == 4
assert st.mean(S.PAY[:4]) == 56.25 and st.median(S.PAY[:4]) == 56.5
assert (sum(S.A), st.mean(S.A), st.median(S.A), st.mode(S.A)) == (40, 8, 7, 7)
assert max(S.B)-min(S.B) == 18 and quart(S.B) == (5.5, 9, 13.5) and 13.5-5.5 == 8
m = st.mean(S.C); sq = [(v-m)**2 for v in S.C]
assert m == 5 and sq == [9,1,1,1,0,0,4,16] and st.pstdev(S.C) == 2 and close(st.stdev(S.C), 2.14, 2)
assert st.median([9,3,7]) == 7
assert quart(S.EX) == (15, 20, 25) and sum(S.EX) == 222 and close(st.mean(S.EX), 24.7, 1)
structure(S)
print("STA04 check: all values and anchors OK")
