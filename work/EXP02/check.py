import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import EXP02 as S
R = Rational; z = lambda e: simplify(e) == 0
x, u, t = symbols("x u t", real=True)
sg = lambda e, v: z(e.subs(x, v))
assert sg(9**x-27**(x-1), 3) and 9**3 == 729 == 27**2 and z(R(1, 4)**R(-7, 4)-8*sqrt(2)) and z(8*sqrt(2)-2**R(7, 2))
assert set(solve(u**2-4*u+3, u)) == {1, 3} and all(sg(9**x-4*3**x+3, v) for v in (0, 1))
assert sg(2**(x+2)+2**x-40, 3) and 4**R(3, 2) == 8 and 2**5-2**3 == 24 and 2**R(-2) == R(1, 4)
assert set(solve(u**2-2*u-8, u)) == {4, -2} and sg(4**x-2**(x+1)-8, 2) and 2**3*4**1 == 32 and 3**(3-1) == 9
import numpy as np
for e, n in ((9**x-4*3**x+3, 2), (4**x-2**(x+1)-8, 1), (2**(x+2)+2**x-40, 1), (9**x-27**(x-1), 1)):
    v = lambdify(x, e)(np.linspace(-5.013, 5.017, 9999)); assert int(np.sum(np.diff(np.sign(v)) != 0)) == n
structure(S); print("EXP02 check: OK")
