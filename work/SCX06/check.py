import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import SCX06 as S
x, y = symbols("x y", real=True); th = symbols("theta", real=True)
z = x + I*y
d2 = lambda a: expand((x - re(a))**2 + (y - im(a))**2)      # |z - a|^2
# idea
assert expand((z-3-4*I) - (z-(3+4*I))) == 0 and expand((z+2)-(z-(-2))) == 0
# ex1
assert solve(d2(4) - d2(2*I), y) == [2*x - 3]
assert (Rational(4+0, 2), Rational(0+2, 2)) == (2, 1) and Rational(2-0, 0-4) == -Rational(1, 2) and -1/Rational(-1, 2) == 2
assert expand(1 + 2*(x-2)) == 2*x - 3
# ex2: ray from -2+i at pi/4
t = symbols("t", positive=True)
w = (-2 + t) + I*(1 + t)
assert simplify(arg(expand(w + 2 - I).subs(t, 5)) - pi/4) == 0 and expand((1+t) - ((-2+t)+3)) == 0
assert arg(-1-I) == -3*pi/4                                 # wrong half of the line
# ex3 ellipse
a, b = 5, sqrt(5**2 - 3**2); assert b == 4 and solve((x-3)+(x+3)-10, x) == [5]
for k in range(12):
    X, Y = 5*cos(k*pi/6 + Rational(1, 7)), 4*sin(k*pi/6 + Rational(1, 7))
    assert abs(N(sqrt((X-3)**2+Y**2) + sqrt((X+3)**2+Y**2)) - 10) < 1e-12
# hook
assert Abs(3+4*I) == 5
r2 = (3+2*cos(th))**2 + (4+2*sin(th))**2
vals = [N(sqrt(r2.subs(th, 2*pi*k/3600))) for k in range(0, 3600, 5)]
assert abs(max(vals)-7) < 1e-4 and abs(min(vals)-3) < 1e-4
for p, m in (((Rational(21, 5), Rational(28, 5)), 7), ((Rational(9, 5), Rational(12, 5)), 3)):
    assert (p[0]-3)**2 + (p[1]-4)**2 == 4 and sqrt(p[0]**2+p[1]**2) == m
# mistakes: |z+1-2i| = 3 centre -1+2i
assert expand((z+1-2*I) - (z-(-1+2*I))) == 0
# exam
assert sorted(solve((x-2)**2 + x**2 - 4, x)) == [0, 2] and expand((x-2)**2 + x**2 - 4) == 2*x**2 - 4*x
A = integrate(Rational(1, 2)*(4*cos(th))**2, (th, 0, pi/4))   # polar area of r = 4cos(theta)
assert simplify(A - (pi + 2)) == 0 and Rational(1, 2)*2*2 + pi*4/4 == pi + 2
structure(S); print("SCX06 check: OK")
