import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import PRB13 as S
R = Rational; x, h, r = symbols("x h r", positive=True); X = symbols("X", real=True)
z0 = lambda e: simplify(e) == 0
def nf(z): return 0.5 * (1 + math.erf(z / 2 ** 0.5))
def nq(p):
    a, b = -9.0, 9.0
    for _ in range(200):
        m = (a + b) / 2; a, b = (m, b) if nf(m) < p else (a, m)
    return a
u = lambda z: 1-nf(z) if z < 4 else .5*math.erfc(z/2**.5)
p, q = u(22/7), u(32/7); assert 1150 < 1/p < 1250 and 390000 < 1/q < 420000 and 300 < p/q < 400 and round(p, 5) == .00084 and round(q*1e6, 1) == 2.4 and round(22/7, 2) == 3.14 and round(32/7, 2) == 4.57 and 1.4 < 10/7 < 1.5
assert round(nf(1.5)-nf(-1.25), 3) == .828 and round(u(1.5), 4) == .0668 and round(u(1.5)/.5, 3) == .134 and round(2*u(1.5), 4) == .1336 and round((1-2*u(1.5))**5, 3) == .488 and round(nf(1), 2) == .84
assert round(nf(1)-nf(-1), 2) == .68 and round(nf(1.2816), 3) == .9 and (245-250)/4 == -1.25 and (256-250)/4 == 1.5
structure(S); print("PRB13 check: OK")
