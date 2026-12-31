import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import PRB12 as S
R = Rational; x, h, r = symbols("x h r", positive=True); X = symbols("X", real=True)
z0 = lambda e: simplify(e) == 0
def nf(z): return 0.5 * (1 + math.erf(z / 2 ** 0.5))
def nq(p):
    a, b = -9.0, 9.0
    for _ in range(200):
        m = (a + b) / 2; a, b = (m, b) if nf(m) < p else (a, m)
    return a
f = R(3, 32)*x*(4-x); E_ = lambda g, f, a, b: integrate(g*f, (x, a, b))
assert E_(1, f, 0, 4) == 1 and E_(x, f, 0, 4) == 2 and E_(x**2, f, 0, 4) == R(24, 5) and round(math.sqrt(.8), 2) == .89 and integrate(4*x**3-x**4, (x, 0, 4)) == R(256, 5)
g = x/8; assert E_(1, g, 0, 4) == 1 and z0(integrate(g, (x, 0, 2*sqrt(2)))-R(1, 2)) and round(2*2**.5, 2) == 2.83 and round(14.4**.5, 2) == 3.79
assert 50*2+30 == 130 and 2500*R(4, 5) == 2000 and round(2000**.5, 2) == 44.72
assert integrate(2*r, (r, 0, 1)) == 1 and integrate(2*r*r, (r, 0, 1)) == R(2, 3) and round(.5**.5, 2) == .71
k = 1/x; assert E_(1, k, 1, E) == 1 and z0(E_(x, k, 1, E)-(E-1)) and z0(E_(x**2, k, 1, E)-(E**2-1)/2) and round(float((E**2-1)/2-(E-1)**2), 3) == .242 and z0(integrate(k, (x, 1, sqrt(E)))-R(1, 2)) and round(math.e**.5, 2) == 1.65
structure(S); print("PRB12 check: OK")
