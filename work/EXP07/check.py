import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import EXP07 as S
R = Rational; z = lambda e: simplify(e) == 0
x, u, t = symbols("x u t", real=True)
l = math.log; k = -l(2)/5730; T = l(0.3)/k; assert round(T, -1) == 9950 and 2*5730 == 11460
k = l(2.4)/3; assert round(k, 3) == 0.292 and round(l(20)/k, 1) == 10.3 and round(l(20)/0.3, 1) == 10.0 and abs(500*math.exp(3*k)-1200) < 1e-9
assert 10**((110-60)/10) == 100000 and 10**(8-4) == 10000 and round(80+10*math.log10(2)) == 83
k = l(4/3)/4; assert abs(200*math.exp(-4*k)-150) < 1e-9 and round(l(2)/k, 1) == 9.6 and round(l(4)/k, 1) == 19.3 and abs(l(4)/k-2*l(2)/k) < 1e-9
structure(S); print("EXP07 check: OK")
