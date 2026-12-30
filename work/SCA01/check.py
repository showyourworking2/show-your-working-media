import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import SCA01 as S
x, y = symbols("x y", real=True)
R = Rational
def dydx(F): return simplify(-diff(F, x)/diff(F, y))
def at(e, p): return simplify(e.subs({x: p[0], y: p[1]}))
f = Function("f")(x); D = diff(f, x)
# rules
assert expand(diff((x**2+1)**2, x) - 2*(x**2+1)*2*x) == 0
assert diff(f**2, x) == 2*f*D and diff(f**3, x) == 3*f**2*D and simplify(diff(x*f, x) - (f + x*D)) == 0 and diff(x**3, x) == 3*x**2
# ex1
E1 = x**2 + 4*y**2 - 8
assert at(E1, (2, 1)) == 0 and simplify(dydx(E1) + x/(4*y)) == 0 and at(dydx(E1), (2, 1)) == -R(1, 2)
assert simplify(diff(x**2+4*f**2, x) - (2*x + 8*f*D)) == 0 and expand(1 - R(1, 2)*(x-2) - (-x/2 + 2)) == 0
# ex2
E2 = x**2 + x*y + y**2 - 12
assert at(E2, (2, 2)) == 0 and simplify(dydx(E2) + (2*x+y)/(x+2*y)) == 0 and at(dydx(E2), (2, 2)) == -1 and at(2*x+y, (2, 2)) == 6 == at(x+2*y, (2, 2))
# ex3
assert expand(x**2 + x*(-2*x) + (-2*x)**2) == 3*x**2 and expand(4*x**2) == expand((-2*x)**2)
sol = solve([E2, 2*x+y], [x, y]); assert set(sol) == {(2, -4), (-2, 4)}
assert all(at(x+2*y, p) != 0 for p in sol)
# hook
E3 = x**2 + y**2 - 25
assert at(E3, (3, -4)) == 0 and at(dydx(E3), (3, -4)) == R(3, 4) and R(3, 4)*R(-4, 3) == -1
assert simplify(diff(-sqrt(25-x**2), x).subs(x, 3)) == R(3, 4)
assert -4 + R(3, 4)*(-1-3) == -7 and -4 + R(3, 4)*(8-3) == -R(1, 4)          # drawn tangent end points
# exam
E4 = x**3 + y**3 - 6*x*y
assert at(E4, (3, 3)) == 0 and at(dydx(E4), (3, 3)) == -1
m = symbols("m"); assert solve(27 + 27*m - 18 - 18*m, m) == [-1]
assert simplify(diff(x**3+f**3, x) - (3*x**2+3*f**2*D)) == 0 and simplify(diff(6*x*f, x) - (6*f+6*x*D)) == 0
assert expand(3 - (x-3)) == -x + 6
for px, py in S.folium()[::9] + S.tail()[::9]: assert abs(px**3+py**3-6*px*py) < 1e-9
for px, py in S.oval(12)[::9]: assert abs(px**2+px*py+py**2-12) < 1e-9
structure(S); print("SCA01 check: OK")
