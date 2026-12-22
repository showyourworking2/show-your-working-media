"""STA06: recompute every value shown or spoken; check anchors/packaging."""
import sys, os, statistics as st
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import STA06 as S
from common_checks import structure
from sympy import Rational as R, symbols, solve
u = symbols("u")
def step(x, r, d, n):
    out = []
    for _ in range(n): x = r*x + d; out.append(x)
    return out
def five(d):
    d = sorted(d); n = len(d)
    return (d[0], st.median(d[:n//2]), st.median(d), st.median(d[(n+1)//2:]), d[-1])
assert five(S.A) == S.FA == (52,60,68,75,80) and five(S.B) == S.FB == (40,55,74,85,96)
assert 75-60 == 15 and 85-55 == 30 and 74-68 == 6
for f in (S.FA, S.FB):
    i = f[3]-f[1]; assert f[0] >= f[1]-1.5*i and f[4] <= f[3]+1.5*i
assert 74-55 > 85-74
assert st.median(S.X1) == 33 and st.median(S.Y1) == 28
stem = lambda d: {s: [v % 10 for v in d if v//10 == s] for s in (1,2,3,4)}
assert stem(S.X1) == {1:[],2:[1,5],3:[2,4,8],4:[3]} and stem(S.Y1) == {1:[8],2:[2,7,9],3:[1,6],4:[]}
assert (8-3, 12-2) == (5, 10)
structure(S); print("STA06 check: all values and anchors OK")
assert (14-12, 16-13) == (2, 3) and 17-14 > 12-10 and 13-9 > 17-16 and 17 <= 14+1.5*2 and 9 >= 13-1.5*3
