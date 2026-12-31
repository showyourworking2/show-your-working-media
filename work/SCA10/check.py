import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import SCA10 as S
R = Rational
x, y, r, h, t = symbols("x y r h t", positive=True)
assert diff(pi*r**2, r).subs(r, 5)*2 == 20*pi and round(float(20*pi), 1) == 62.8
V = pi*(h/2)**2*h/3; assert V == pi*h**3/12 and diff(V, h).subs(h, 4) == 4*pi and 2/(4*pi) == 1/(2*pi) and round(1/(2*math.pi), 2) == .16
s = symbols("s"); assert solve(R(18, 10)*(x+s)-R(54, 10)*s, s) == [x/2] and 1.5/2 == .75
f = lambda v: v/math.sqrt(25-v*v); assert f(3) == .75 and round(f(4), 2) == 1.33 and round(f(4.9), 2) == 4.92 and round(math.sqrt(25-4.9**2), 1) == 1.0
assert 100/diff(4*pi*r**3/3, r).subs(r, 5) == 1/pi and round(1/math.pi, 2) == .32 and diff(4*pi*r**2, r).subs(r, 5)/pi == 40 and round(math.sqrt(250/math.pi), 1) == 8.9 and abs(100/(4*math.pi*.1)-250/math.pi) < 1e-9
structure(S); print("SCA10 check: OK")
