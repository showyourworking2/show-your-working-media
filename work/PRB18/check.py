import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
from itertools import combinations
import PRB18 as S
R = Rational
r = lambda v, n: round(v, n)
assert 12/6 == 2 and r(498-3.92, 1) == 494.1 and r(498+3.92, 1) == 501.9 and r((1.96*12)**2, 2) == 553.19 and 1.96*12/553**.5 > 1 >= 1.96*12/554**.5
assert (62.4+67.6)/2 == 65 and r((67.6-62.4)/2, 9) == 2.6 and r(2.6*8/1.96, 1) == 10.6
e = 1.96*2/50**.5; assert r(e, 2) == .55 and (r(19.4-e, 2), r(19.4+e, 2)) == (18.85, 19.95); e = 1.96*2/6; assert (r(19.4-e, 2), r(19.4+e, 2)) == (18.75, 20.05)
assert r(1.96*1.5, 2) == 2.94 and (r(34-2.94, 1), r(34+2.94, 1)) == (31.1, 36.9) and r(2.576*15/2, 2) == 19.32 and r((2.576*15/2)**2, 1) == 373.3 and 2.576*15/374**.5 <= 2 < 2.576*15/373**.5
F = lambda z: math.erf(z/2**.5); assert [r(F(z), 3) for z in (1.645, 1.96, 2.576)] == [.9, .95, .99]
structure(S); print("PRB18 check: OK")
