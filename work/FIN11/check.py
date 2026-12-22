"""FIN11: recompute every value shown or spoken; check anchors/packaging."""
import sys, os, statistics as st
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import FIN11 as S
from common_checks import structure
from sympy import Rational as R, symbols, solve
u = symbols("u")
def step(x, r, d, n):
    out = []
    for _ in range(n): x = r*x + d; out.append(x)
    return out
assert 20000*(1-3*R(15,100)) == 11000
assert step(20000, R(85,100), 0, 3) == [17000, 14450, R(122825,10)]
assert step(5000, 1, 300, 2)[-1] == 5600 and step(5000, R(106,100), 0, 2)[-1] == 5618
assert R(6,100)/12 == R(5,1000) and step(4800, R(1005,1000), 0, 1) == [4824]
v = step(8000, R(3,4), 0, 4)
assert v == [6000, 4500, 3375, R(253125,100)] and v[2] >= 3000 > v[3]
structure(S); print("FIN11 check: all values and anchors OK")
w = step(5000, R(106,100), 0, 4); assert w[2] < 6000 < w[3] and round(float(w[2]),2) == 5955.08 and round(float(w[3])) == 6312
