"""STA03: recompute every value shown or spoken; check anchors/packaging."""
import sys, os, math, statistics as st
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import STA03 as S
from common_checks import structure
from sympy import symbols, solve, log, expand, N
close = lambda a, b, d=3: abs(float(a) - b) < 0.5 * 10**-d
def quart(d):
    d = sorted(d); n = len(d)
    return (st.median(d[:n//2]), st.median(d), st.median(d[(n+1)//2:]))
assert len(S.TIMES) == 20
assert [sum(10*i <= t < 10*i+10 for t in S.TIMES) for i in range(6)] == S.TFREQ
stems = {k: [t % 10 for t in S.TIMES if t // 10 == k] for k in range(6)}
assert stems == {0:[5,8],1:[2,4,5,7,8],2:[1,2,2,4,5,7,9],3:[1,3,6],4:[1,8],5:[7]}
assert st.multimode(S.SIBS) == [2] and S.SIBS.count(6) == 1 and 5 not in S.SIBS
assert sum(S.HEIGHTS) == 20 and max(S.HEIGHTS) == S.HEIGHTS[3] and sum(S.HEIGHTS[3:]) / 20 == 0.5
structure(S)
print("STA03 check: all values and anchors OK")
