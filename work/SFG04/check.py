import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import SFG04 as S
x, y, t = symbols("x y t", real=True); R = Rational
z = lambda e: simplify(e) == 0
SM = [R(k, 20) for k in range(-200, 201)]
def solset(cond, f, skip=()):
    """The claimed solution set f agrees with the inequality cond at every sample (skip = undefined points)."""
    return all(bool(cond(s)) == bool(f(s)) for s in SM if s not in skip)
assert expand((2*(2*t+1)-5) - (4*t-3)) == 0 and (2*0+1, 4*0-3) == (1, -3) and (2*3+1, 4*3-3) == (7, 9) and expand(4*(x-1)/2-3) == 2*x-5
assert z((4*t)**2/8 - 2*t**2) and z((4*t)**2 - 8*(2*t**2)); a = symbols("a"); assert expand((2*a*t)**2 - 4*a*(a*t**2)) == 0
assert z((4*cos(t))**2+(4*sin(t))**2 - 16) and (4*cos(0), 4*sin(0)) == (4, 0) and (4*cos(pi), 4*sin(pi)) == (-4, 0) and 4*sin(pi/2) == 4
assert z((1+3*cos(t)-1)**2 + (2+3*sin(t)-2)**2 - 9) and not z((1+3*cos(t))**2+(2+3*sin(t))**2-9)
assert z(cos(2*t) - (1-2*sin(t)**2)) and z(cos(2*t) - (1 - 2*(3*sin(t))**2/9)) and 1-R(2*9, 9) == -1
assert solve(1-2*x**2/9, x) == [-3*sqrt(2)/2, 3*sqrt(2)/2]
structure(S); print("SFG04 check: OK")
