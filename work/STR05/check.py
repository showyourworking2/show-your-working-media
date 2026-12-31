import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import STR05 as S
R = Rational; z = lambda e: simplify(e) == 0
x, t = symbols("x t", real=True)
eq = lambda f, g: all(abs(N((f-g).subs(x, v))) < 1e-9 for v in (0.2, 1.3, 2.9, 5.1))
assert eq(cot(x)-tan(x), 2*cot(2*x)) and eq((1-cos(x))/sin(x), tan(x/2))
T = tan(x/2); assert eq(sin(x), 2*T/(1+T**2)) and eq(cos(x), (1-T**2)/(1+T**2)) and z(1-(1-t**2)/(1+t**2)-2*t**2/(1+t**2))
assert solve(2*t+1-t**2+(1+t**2), t) == [-1]
D = Interval(0, 2*pi)
assert all((sin(v)+cos(v)) == -1 for v in (pi, 3*pi/2)) and solveset(sin(2*x)-sin(x), x, D) == FiniteSet(0, pi/3, pi, 5*pi/3, 2*pi)
import numpy as np
X = np.linspace(0, 2*np.pi, 2000001); near = X[np.abs(np.sin(X)+np.cos(X)+1) < 1e-5]; assert all(min(abs(v-np.pi), abs(v-1.5*np.pi)) < 1e-3 for v in near)
assert all(cos(2*(s*pi/6+k*pi)) == R(1, 2) for s in (1, -1) for k in range(-2, 3)); X = np.linspace(0, 2*np.pi, 100000); assert np.sum(np.diff(np.sign(np.cos(2*X)-0.5)) != 0) == 4
assert eq(cos(3*x), 4*cos(x)**3-3*cos(x)) and expand((2*t**2-1)*t-2*(1-t**2)*t) == 4*t**3-3*t
h = lambda v: 8*np.cos(v)**3-6*np.cos(v)-1
assert all(abs(h(k*np.pi/9)) < 1e-9 for k in (1, 5, 7)) and np.sum(np.diff(np.sign(h(np.linspace(0, np.pi, 100000)))) != 0) == 3
structure(S); print("STR05 check: OK")
