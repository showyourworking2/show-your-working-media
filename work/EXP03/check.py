import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import EXP03 as S
R = Rational; z = lambda e: simplify(e) == 0
x, u, t = symbols("x u t", real=True)
lg = lambda b, v: math.log(v)/math.log(b); n = lambda a, b: abs(a-b) < 1e-12
assert 3**4 == 81 and 2**R(-3) == R(1, 8) and 9**R(3, 2) == 27 and n(lg(2, 8)+lg(2, 4), 5) and 2**5 == 32 == 8*4 and round(lg(2, 12), 1) == 3.6
assert n(2*lg(5, 10)-lg(5, 4), 2) and round(lg(2, 10), 2) == 3.32 and round(lg(10, 2), 3) == 0.301 and n(lg(8, 32), 5/3)
assert n(lg(10, 45), 2*lg(10, 3)+1-lg(10, 2)) and n(lg(2, 16)+lg(4, 16), 6) and lg(2, 8)/lg(2, 4) == 1.5
structure(S); print("EXP03 check: OK")
