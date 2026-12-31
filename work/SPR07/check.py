import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import SPR07 as S
R = Rational; z = lambda e: simplify(e) == 0
x, t = symbols("x t", real=True)
import math
def ang(P, V, Q):
    a, b = (P[0]-V[0], P[1]-V[1]), (Q[0]-V[0], Q[1]-V[1])
    return math.degrees(math.acos((a[0]*b[0]+a[1]*b[1])/math.hypot(*a)/math.hypot(*b)))
n = lambda a, b: abs(a-b) < 1e-6
p, O, A, B = S.p, S.O, S.A, S.B
assert n(ang(A, O, B), 110) and all(n(ang(A, p(d), B), 55) for d in (60, 95, 120, 130, 100))
assert n(ang(p(180), p(65), p(0)), 90) and n(ang(p(100), p(200), p(310)), 75) and n(ang(p(310), p(20), p(100)), 105)
q = p(100); Q = p(280); assert n(ang(A, O, Q), 2*ang(A, q, O)) and n(ang(B, O, Q), 2*ang(B, q, O)) and n(ang(O, A, q), ang(A, q, O))
T = (7.8, 3); assert n(ang(O, p(60), T), 90) and n(math.dist(T, p(60)), math.dist(T, p(-60)))
T = (3+2.4/math.cos(math.radians(65)), 3); assert n(ang(O, p(65), T), 90) and n(ang(p(65), T, p(-65)), 50) and 360-180-50 == 130 and n(ang(p(65), p(170), p(-65)), 65)
P = p(0); a, b = p(50), p(-50); assert n(ang(a, O, b), 100) and n(ang(a, P, b), 130) and (360-100)/2 == 130
A1, B1, C1, T1 = p(270), p(20), p(130), (6.3, 0.6); assert n(ang(T1, A1, B1), ang(A1, C1, B1)) and ang(T1, A1, B1) < 90 and n(ang(A1, O, B1), 2*ang(T1, A1, B1))
v = symbols("v"); assert expand(180-2*(90-v)) == 2*v
structure(S); print("SPR07 check: OK")
