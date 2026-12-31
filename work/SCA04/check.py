import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import SCA04 as S
x = symbols("x", real=True); u = symbols("u"); R = Rational
z = lambda e: simplify(e) == 0 or all(abs(N(e.subs(x, p))) < 1e-12 for p in (R(1, 7), R(5, 4), -R(2, 3), R(9, 4)))
anti = lambda F, f: z(diff(F, x) - f)
s, c = sin(x), cos(x)
assert z(diff(s**3/3, x) - s**2*c)
assert z(cos(2*x) - (1-2*s**2)) and z(cos(2*x) - (2*c**2-1)) and z(s**2 - (1-cos(2*x))/2) and z(c**2 - (1+cos(2*x))/2)
assert anti(tan(x)-x, tan(x)**2) and z(tan(x)**2 - (sec(x)**2-1))
assert anti(x/2 + sin(6*x)/12, cos(3*x)**2) and z(cos(3*x)**2 - (1+cos(6*x))/2)
assert anti(-c + c**3/3, s**3) and expand(diff(-u+u**3/3, u) + (1-u**2)) == 0
assert anti(s**3/3 - s**5/5, s**2*c**3) and expand(u**2*(1-u**2)) == u**2-u**4
assert anti(x/2 - sin(2*x)/4, s**2) and z(diff(x/2 - sin(2*x)/4, x) - (R(1, 2) - cos(2*x)/2))
assert z(sin(3*x)**2 - (1-cos(6*x))/2) and not z(sin(3*x)**2 - (1-cos(3*x))/2) and (1-cos(0))/2 == 0 and (1+cos(0))/2 == 1
# exam
assert z(s*c - sin(2*x)/2) and z(s**2*c**2 - sin(2*x)**2/4) and z(s**2*c**2 - (1-cos(4*x))/8)
F = (x - sin(4*x)/4)/8; assert anti(F, s**2*c**2) and F.subs(x, pi/4) - F.subs(x, 0) == pi/32
assert abs(N(Integral(s**2*c**2, (x, 0, pi/4))) - N(pi/32)) < 1e-9
structure(S); print("SCA04 check: OK")
