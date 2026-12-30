import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import SCA02 as S
x = symbols("x", real=True); y = symbols("y", real=True); a = symbols("a", positive=True); R = Rational
z = lambda e: simplify(e) == 0
def num0(e, pts=(R(1, 7), -R(2, 9), R(3, 10))): return all(abs(N(e.subs(x, p))) < 1e-12 for p in pts)
# three results and the derivation
assert z(diff(asin(x), x) - 1/sqrt(1-x**2)) and z(diff(acos(x), x) + 1/sqrt(1-x**2)) and z(diff(atan(x), x) - 1/(1+x**2))
assert diff(sin(y), y) == cos(y) and num0(cos(asin(x)) - sqrt(1-x**2)) and cos(pi/2) == 0 and cos(-pi/2) == 0
# ex1 and general forms
assert z(diff(atan(x/2), x) - 2/(4+x**2)) and expand(2*(1+x**2/4)) == 2 + x**2/2 and z(1/(2+x**2/2) - 2/(4+x**2))
assert z(diff(atan(x/a), x) - a/(a**2+x**2)) and num0((diff(asin(x/a), x) - 1/sqrt(a**2-x**2)).subs(a, 3))
# ex2
d = diff(x*acos(x), x); assert z(d - (acos(x) - x/sqrt(1-x**2)))
g = d.subs(x, R(1, 2)); assert z(g - (pi/3 - 1/sqrt(3))) and acos(R(1, 2)) == pi/3 and sqrt(1-R(1, 4)) == sqrt(3)/2 and abs(N(g) - 0.47) < 0.005
# ex3
f = y**3 + y
assert f.subs(y, 2) == 10 and diff(f, y) == 3*y**2 + 1 and diff(f, y).subs(y, 2) == 13 and solve(f - 10, y) == [2]
assert abs((S.cbrt_inv(10.001) - S.cbrt_inv(9.999))/0.002 - 1/13) < 1e-6
# hook, mistakes
assert num0(diff(asin(3*x), x) - 3/sqrt(1-9*x**2)) and expand((3*x)**2) == 9*x**2
assert num0(diff(acos(5*x), x) + 5/sqrt(1-25*x**2), (R(1, 7), -R(1, 9))) and z(diff(1/sin(x), x) + cos(x)/sin(x)**2)
# exam
h = atan(2*x); m = diff(h, x)
assert z(m - 2/(1+4*x**2)) and m.subs(x, R(1, 2)) == 1 and h.subs(x, R(1, 2)) == pi/4 and expand(pi/4 + (x-R(1, 2)) - (x - R(1, 2) + pi/4)) == 0
structure(S); print("SCA02 check: OK")
