import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import SCA05 as S
x = symbols("x", real=True); R = Rational
PTS = (R(17, 10), R(23, 10), R(29, 10))
def z(e, pts=PTS): return simplify(e) == 0 or all(abs(N(e.subs(x, p))) < 1e-12 for p in pts)
def anti(F, f, pts=PTS): return z(diff(F, x) - f, pts)
def quad(f, a, b, v): return abs(N(Integral(f, (x, a, b))) - N(v)) < 1e-9
assert z(2/((x-1)*(x+1)) - (1/(x-1) - 1/(x+1))) and discriminant(x**2-1, x) > 0
assert anti(log(3*x+2)/3, 1/(3*x+2)) and not anti(2*log(x**2-1), 2/(x**2-1))
f1 = (5*x+1)/((x-1)*(x+2)); assert z(apart(f1) - (2/(x-1) + 3/(x+2))) and anti(2*log(x-1)+3*log(x+2), f1)
assert (5*1+1, 1+2, 5*-2+1, -2-1) == (6, 3, -9, -3)
f2 = (3*x+1)/(x-1)**2; assert z(f2 - (3/(x-1) + 4/(x-1)**2)) and anti(3*log(x-1) - 4/(x-1), f2)
f3 = (3*x**2+3*x+4)/((x-1)*(x**2+4)); assert z(f3 - (2/(x-1) + (x+4)/(x**2+4))) and anti(2*log(x-1) + log(x**2+4)/2 + 2*atan(x/2), f3)
assert expand(2*(x**2+4)+(x+4)*(x-1)) == 3*x**2+3*x+4 and 3+3+4 == 10 and 4*2-4 == 4 and 2+1 == 3
assert anti(log((x-1)/(x+1)), 2/(x**2-1))
assert anti(log(2*x+1)/2, 1/(2*x+1)) and z(x**2/(x**2-1) - (1 + 1/(x**2-1)))
g = (x+5)/(x**2+x-2); assert expand((x-1)*(x+2)) == x**2+x-2 and z(g - (2/(x-1) - 1/(x+2)))
F = 2*log(x-1) - log(x+2); assert anti(F, g) and F.subs(x, 4) == 2*log(3)-log(6) and F.subs(x, 2) == -log(4)
assert abs(N(F.subs(x, 4)-F.subs(x, 2)-log(6))) < 1e-12 and R(9*4, 6) == 6 and quad(g, 2, 4, log(6))
structure(S); print("SCA05 check: OK")
