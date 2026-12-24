"""CAL16: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import pi, Rational as R, sqrt, diff, symbols, simplify, N
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import CAL16 as S
from common_checks import structure
x, r = symbols("x r", positive=True)
# idea graph: tangent to x^2 at x = 1 is 2x - 1
assert diff(x**2, x).subs(x, 1) == 2 and 2*1 - 1 == 1
# example 1
d1 = diff(x**3, x); assert d1 == 3*x**2 and d1.subs(x, 2) == 12
dx = R(201, 100) - 2; assert dx == R(1, 100) and 12*dx == R(12, 100)
assert R(201, 100)**3 - 8 == R(120601, 1000000)
# example 2
d2 = diff(sqrt(x), x); assert simplify(d2 - 1/(2*sqrt(x))) == 0 and d2.subs(x, 16) == R(1, 8)
assert R(1, 8)*R(2, 10) == R(25, 1000) and 4 + R(25, 1000) == R(4025, 1000)
assert round(float(N(sqrt(R(162, 10)), 20)), 4) == 4.0249
# hook / back to hook
dA = diff(pi*r**2, r); assert dA == 2*pi*r and dA.subs(r, 10) == 20*pi and 20*pi*R(1, 10) == 2*pi
assert round(float(2*pi), 2) == 6.28
ex = pi*(R(101, 10)**2 - 100); assert simplify(ex - R(201, 100)*pi) == 0 and round(float(ex), 2) == 6.31
# percentage change (sphere)
V = R(4, 3)*pi*r**3; dV = diff(V, r); assert simplify(dV - 4*pi*r**2) == 0
dVe = dV*R(2, 100)*r; assert simplify(dVe - R(8, 100)*pi*r**3) == 0 and simplify(dVe/V - R(6, 100)) == 0 and R(6, 100) == 3*R(2, 100)
# mistakes
assert 12*R(201, 100) != 12*R(1, 100)
# exam (cube)
dC = diff(x**3, x); assert dC.subs(x, 20) == 3*400 == 1200 and 1200*R(1, 10) == 120
assert 20**3 == 8000 and R(120, 8000) == R(15, 1000) and R(1, 10)/20 == R(5, 1000) and 3*R(5, 1000) == R(15, 1000)
assert R(201, 10)**3 - 8000 == R(120601, 1000)   # exact change, for reference
structure(S); print("CAL16 check: all values and anchors OK")
