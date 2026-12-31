import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
from itertools import combinations
import MAT07 as S
R = Rational
L = Matrix([[0, 2, 1], [R(1, 2), 0, 0], [0, R(2, 5), 0]]); s = Matrix([60, 30, 10]); out = [s]
for _ in range(3): out.append(L*out[-1])
assert [list(v) for v in out[1:]] == [[70, 30, 12], [72, 35, 12], [82, 36, 14]] and [sum(v) for v in out] == [100, 112, 119, 132] and L**3*s == out[3]
lam = max(re(N(v)) for v in L.eigenvals()); assert abs(lam-1.088) < .0005 and R(1, 2)*2+R(1, 2)*R(2, 5) == R(6, 5)
A = L**60*s; assert abs(sum(L*A)/sum(A)-1.088) < .001
M = Matrix([[1, 1], [R(3, 4), 0]]); assert M*Matrix([200, 100]) == Matrix([300, 150]) == R(3, 2)*Matrix([200, 100])
X = Matrix([[R(2, 5), R(3, 2), 1], [R(1, 2), 0, 0], [0, R(2, 5), 0]]); t = Matrix([200, 100, 50]); assert X*t == Matrix([280, 100, 40]) and X*X*t == Matrix([302, 140, 40]) and sum(X*X*t) == 482
l2 = max(re(N(v)) for v in X.eigenvals()); print("exam long-run factor", l2); assert round(float(l2), 2) == 1.18 == 2360/2000
a, b = sum(L**50*s), sum(L**51*s); assert round(a) == 6903 and round(b) == 7511 and abs(float(b/a)-1.088) < .0001
structure(S); print("MAT07 check: OK")
