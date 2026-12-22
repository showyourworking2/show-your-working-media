"""EXP04: recompute every value shown or spoken; check anchors/packaging."""
import sys, os, math, statistics as st
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import EXP04 as S
from common_checks import structure
from sympy import symbols, solve, log, expand, N
close = lambda a, b, d=3: abs(float(a) - b) < 0.5 * 10**-d
def quart(d):
    d = sorted(d); n = len(d)
    return (st.median(d[:n//2]), st.median(d), st.median(d[(n+1)//2:]))
x, u = symbols("x u")
assert sorted(solve(x*(x-2)-2**3, x)) == [-2, 4] and math.log2(4) + math.log2(4-2) == 3
assert 2**5 == 32 and 3**2 < 20 < 3**3
assert close(math.log(20)/math.log(3), 2.727)
assert close(math.log(40)/math.log(5), 2.292) and close((math.log(40)/math.log(5)+1)/2, 1.646)
assert solve(2*x+1-9, x) == [4]
assert expand((x-4)*(x+2)) == x**2-2*x-8
assert 2*3**3 == 54
assert sorted(solve(u**2-6*u+8, u)) == [2, 4]
assert all(4**v - 6*2**v + 8 == 0 for v in (1, 2))
structure(S)
print("EXP04 check: all values and anchors OK")
