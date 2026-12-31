import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
from itertools import combinations
import MEA08 as S
R = Rational
tr = lambda d, h: R(h, 2)*(d[0]+d[-1]+2*sum(d[1:-1]))
assert tr(S.CR, 10) == 950 and sum(S.CR[1:-1]) == 76 and 950*400 == 380000 and 40*18 == 720 and 720*400 == 288000 and 380000-288000 == 92000 and 5*sum(S.CR) == 570
sh = lambda p: abs(sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(p, p[1:]+p[:1])))/2
assert sh([(0, 0), (15, 20), (40, 24), (60, 0), (25, -30)]) == 1840 == 150+550+240+900
v = [.5*40*50, .5*50*30*math.sin(math.radians(120)), .5*30*40*math.sin(math.radians(150))]; assert round(v[1], 1) == 649.5 and round(v[2], 6) == 300 and abs(sum(v)-1950) < 1 and abs(sh([S.OA, S.OB, S.OC])-sum(v)) < 1e-6
assert tr(S.XR, 15) == 2190 and sum(S.XR[1:-1]) == 115 and abs(2190*.03-65.7) < 1e-9
structure(S); print("MEA08 check: OK")
