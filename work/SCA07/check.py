import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import SCA07 as S
x = symbols("x", real=True); R = Rational
PTS = (R(17, 10), R(23, 10), R(29, 10))
def z(e, pts=PTS): return simplify(e) == 0 or all(abs(N(e.subs(x, p))) < 1e-12 for p in pts)
def anti(F, f, pts=PTS): return z(diff(F, x) - f, pts)
def quad(f, a, b, v): return abs(N(Integral(f, (x, a, b))) - N(v)) < 1e-9
a = symbols("a", positive=True)
assert discriminant(x**2+4*x+13, x) == -36
assert z((diff(asin(x/a), x) - 1/sqrt(a**2-x**2)).subs(a, 4)) and z(diff(atan(x/a), x) - a/(a**2+x**2)) and z((diff(atan(x/a)/a, x) - 1/(a**2+x**2)).subs(a, 3))
s = (R(1, 5), -R(3, 7), R(9, 10))
assert anti(asin(x/5), 1/sqrt(25-x**2), s) and anti(3*atan(x/2), 6/(4+x**2))
assert anti(asin(2*x/3)/2, 1/sqrt(9-4*x**2), s)
assert expand(9-(x-2)**2) == 5+4*x-x**2 and expand((x-2)**2-4) == x**2-4*x and anti(asin((x-2)/3), 1/sqrt(5+4*x-x**2))
assert expand((x+2)**2+9) == x**2+4*x+13 and anti(atan((x+2)/3)/3, 1/(x**2+4*x+13))
assert anti(atan(x/3)/3, 1/(9+x**2)) and anti(log(9+x**2)/2, x/(9+x**2))
F = log(x**2+9)/2 + atan(x/3); g = (x+3)/(x**2+9)
assert anti(F, g) and F.subs(x, 3) == log(18)/2+pi/4 and F.subs(x, 0) == log(9)/2 and abs(N(F.subs(x, 3)-F.subs(x, 0)-(log(2)/2+pi/4))) < 1e-12 and quad(g, 0, 3, log(2)/2+pi/4)
structure(S); print("SCA07 check: OK")
