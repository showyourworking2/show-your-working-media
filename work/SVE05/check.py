import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import SVE05 as S
R = Rational; z0 = lambda e: simplify(e) == 0
v = lambda n: Matrix(symbols(n+"1 "+n+"2 "+n+"3", real=True)); a, b, c, d = map(v, "abcd"); h = R(1, 2); Z = zeros(3, 1)
E0 = lambda m: m.applyfunc(expand) == Z
assert E0(h*b-h*a - h*(b-a)); assert E0(a + h*(c-a) - h*(a+c))
assert expand((a+c).dot(c-a) - (c.dot(c)-a.dot(a))) == 0 and expand(a.dot(c)-a.dot(a)+c.dot(c)-c.dot(a) - (a+c).dot(c-a)) == 0
P, Q, Rr, Ss = h*(a+b), h*(b+c), h*(c+d), h*(d+a)
assert E0(Q-P-h*(c-a)) and E0(Rr-Ss-h*(c-a))
assert expand((a-c).dot(-a-c) - (-a.dot(a)-a.dot(c)+c.dot(a)+c.dot(c))) == 0 and expand((a-c).dot(-a-c) - (c.dot(c)-a.dot(a))) == 0
# drawn figures
near = lambda p, q: all(abs(u-w) < 1e-9 for u, w in zip(p, q))
sub = lambda p, q: (p[0]-q[0], p[1]-q[1])
assert near(sub(S.Q, S.PP), sub(S.R, S.S))
assert near((5.6+2.8-1, 1.6+4.4-1), (7.4, 5)) and near((5+2-1, 2+5-1), (6, 6)) and 4**2+1 == 1+4**2 and (6-1)*(2-5)+(6-1)*(5-2) == 0
assert abs((4.9-3.4)**2+(5.5-3.5)**2 - 2.5**2) < 1e-9 and abs((0.9-4.9)*(5.9-4.9)+(3.5-5.5)*(3.5-5.5)) < 1e-9
structure(S); print("SVE05 check: OK")
