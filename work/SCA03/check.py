import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import SCA03 as S
x = symbols("x", positive=True); u = symbols("u", positive=True); R = Rational
anti = lambda F, f: simplify(diff(F, x) - f) == 0
assert expand(diff((x**2+1)**6, x) - 6*(x**2+1)**5*2*x) == 0 and len(Poly((x**2+1)**5, x).terms()) == 6
assert anti(exp(x**2)/2, x*exp(x**2))
# ex2
f = 3*x**2*sqrt(x**3+1); F = R(2, 3)*(x**3+1)**R(3, 2)
assert anti(F, f) and simplify(F.subs(x, 2) - F.subs(x, 0)) == R(52, 3)
assert integrate(sqrt(u), (u, 1, 9)) == R(52, 3) == R(2, 3)*(27-1) and Integer(9)**R(3, 2) == 27 and 2**3+1 == 9 and 0**3+1 == 1
assert abs(N(Integral(f, (x, 0, 2))) - 52/3) < 1e-9
# ex3
assert anti(R(2, 5)*(x+1)**R(5, 2) - R(2, 3)*(x+1)**R(3, 2), x*sqrt(x+1)) and simplify((u-1)*sqrt(u) - (u**R(3, 2) - sqrt(u))) == 0
# hook
assert anti((x**2+1)**6/6, 2*x*(x**2+1)**5)
# mistakes
assert integrate(2*x*(x**2+1)**3, (x, 0, 2)) == integrate(u**3, (u, 1, 5)) != integrate(u**3, (u, 0, 2))
assert anti(sin(x**2)/2, x*cos(x**2))
# exam
assert cos(0) == 1 and cos(pi/3) == R(1, 2) and diff(cos(x), x) == -sin(x)
assert simplify(-log(R(1, 2)) - log(2)) == 0 and abs(N(Integral(tan(x), (x, 0, pi/3))) - N(log(2))) < 1e-9 and tan(pi/3) == sqrt(3)
structure(S); print("SCA03 check: OK")
