import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import STR02 as S
R = Rational; z = lambda e: simplify(e) == 0
x, t = symbols("x t", real=True)
eq = lambda f, g: all(abs(N((f-g).subs(x, v))) < 1e-9 for v in (0.2, 1.3, 2.9, 5.1))
f = sqrt(3)*sin(x)+cos(x)
assert eq(f, 2*sin(x+pi/6)) and f.subs(x, 0) == 1 == 2*sin(pi/6) and eq(cos(x)-sin(x), sqrt(2)*cos(x+pi/4))
import numpy as np
def roots(g, a, b):
    F = lambdify(x, g); X = np.linspace(a, b, 200001); v = F(X); return sorted({round(float(q), 3) for q in X[1:-1][(np.abs(v[1:-1]) <= np.abs(v[:-2])) & (np.abs(v[1:-1]) <= np.abs(v[2:])) & (np.abs(v[1:-1]) < 1e-4)]} | {round(float(q), 3) for q in (a, b) if abs(F(q)) < 1e-9})
got = roots(f-1, 0, 2*np.pi); assert len(got) == 3 and np.allclose(got, [0, 2*np.pi/3, 2*np.pi], atol=2e-3), got
assert eq(3*sin(x)+4*cos(x), 5*sin(x+atan(R(4,3)))) and round(float(atan(R(4,3))), 2) == 0.93 and round(float(pi/2-atan(R(4,3))), 2) == 0.64
g = sin(x)-sqrt(3)*cos(x); assert eq(g, 2*sin(x-pi/3)) and g.subs(x, 11*pi/6) == -2 and 6/(4-R(2)) == 3 and 3*pi/2+pi/3 == 11*pi/6
X = np.linspace(0, 2*np.pi, 200001); v = lambdify(x, 6/(4+g))(X); assert abs(v.max()-3) < 1e-6 and abs(X[v.argmax()]-11*np.pi/6) < 1e-3
structure(S); print("STR02 check: OK")
