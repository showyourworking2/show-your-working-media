import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import SFG05 as S
x, y, t = symbols("x y t", real=True); R = Rational
z = lambda e: simplify(e) == 0
SM = [R(k, 20) for k in range(-200, 201)]
def solset(cond, f, skip=()):
    """The claimed solution set f agrees with the inequality cond at every sample (skip = undefined points)."""
    return all(bool(cond(s)) == bool(f(s)) for s in SM if s not in skip)
a, b, c = symbols("alpha beta gamma"); k = symbols("k")
assert expand(k*(x-a)*(x-b) - k*(x**2-(a+b)*x+a*b)) == 0
assert expand((x-a)*(x-b)*(x-c) - (x**3-(a+b+c)*x**2+(a*b+b*c+c*a)*x-a*b*c)) == 0
r = solve(x**2-6*x+4, x); assert set(r) == {3-sqrt(5), 3+sqrt(5)} and z(r[0]**2+r[1]**2-28) and 36-8 == 28
r = solve(2*x**2-8*x+3, x); assert z(r[0]+r[1]-4) and z(r[0]*r[1]-R(3, 2)) and z(1/r[0]+1/r[1]-R(8, 3)) and 4/R(3, 2) == R(8, 3)
assert solve(x**3-10*x**2+31*x-30, x) == [2, 3, 5] and 2*3+3*5+5*2 == 31
P = x**3-3*x+2; assert roots(P, x) == {1: 2, -2: 1} and solve(diff(P, x), x) == [-1, 1] and P.subs(x, 1) == 0 and P.subs(x, -1) == 4
r = solve(x**2+5*x+3, x); assert z(r[0]+r[1]+5)
assert expand((x-2)**2*(x+3)) == x**3-x**2-8*x+12 and 2*2*-3 == -12 and 4-6-6 == -8
structure(S); print("SFG05 check: OK")
