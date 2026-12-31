import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import CAL02 as S
R = Rational; x, h, r = symbols("x h r", positive=True); X = symbols("X", real=True)
z0 = lambda e: simplify(e) == 0
def nf(z): return 0.5 * (1 + math.erf(z / 2 ** 0.5))
def nq(p):
    a, b = -9.0, 9.0
    for _ in range(200):
        m = (a + b) / 2; a, b = (m, b) if nf(m) < p else (a, m)
    return a
fp = lambda f: limit((f(x+h)-f(x))/h, h, 0)
assert z0(fp(lambda t: t**2+5*t)-(2*x+5)) and z0(((x+h)**2+5*(x+h)-x**2-5*x)/h-(2*x+h+5)) and z0(fp(lambda t: 1/t)+1/x**2) and z0(1/(x+h)-1/x+h/(x*(x+h)))
assert z0(((3+h)**2-9)/h-(6+h)) and z0(expand((x+h)**3)-(x**3+3*x**2*h+3*x*h**2+h**3))
assert z0(((x+h)**3-2*(x+h)-x**3+2*x)/h-(3*x**2+3*x*h+h**2-2)) and (3*x**2-2).subs(x, 2) == 10
assert round((2**.01-1)/.01, 4) == 0.6956 and round((2**.01-2**-.01)/.02, 4) == 0.6932 and round(math.log(2), 4) == 0.6931
structure(S); print("CAL02 check: OK")
