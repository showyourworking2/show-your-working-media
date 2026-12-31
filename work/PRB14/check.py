import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import PRB14 as S
R = Rational; x, h, r = symbols("x h r", positive=True); X = symbols("X", real=True)
z0 = lambda e: simplify(e) == 0
def nf(z): return 0.5 * (1 + math.erf(z / 2 ** 0.5))
def nq(p):
    a, b = -9.0, 9.0
    for _ in range(200):
        m = (a + b) / 2; a, b = (m, b) if nf(m) < p else (a, m)
    return a
assert round(nq(.98), 3) == 2.054 and round(100+15*nq(.98), 1) == 130.8 and round((1-nf(2))*100, 1) == 2.3
assert round(60+8*nq(.85), 1) == 68.3 and round(nq(.85), 3) == 1.036 and round(nq(.95), 3) == 1.645 and round(500-6*nq(.95), 1) == 490.1 and round(500+6*nq(.95), 1) == 509.9 and round(6*nq(.95), 2) == 9.87
assert round(nq(.04), 3) == -1.751 and round(-10/nq(.04), 2) == 5.71 and round(100+15*nq(.1), 1) == 80.8 and round(100+15*nq(.9), 1) == 119.2
s = 15/(nq(.8)-nq(.1)); assert round(nq(.1), 3) == -1.282 and round(nq(.8), 3) == .842 and round(s, 1) == 7.1 and round(20-s*nq(.1), 1) == 29.1 and round(nq(.8)-nq(.1), 3) in (2.123, 2.124)
structure(S); print("PRB14 check: OK")
