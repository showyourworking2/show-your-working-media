"""MAT03: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import Matrix, Rational as R, nsimplify
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import MAT03 as S
from common_checks import structure
M = lambda rows: Matrix([[nsimplify(c) for c in r] for r in rows])
# hook / back to hook
Q, PR = M(S.Q), M(S.PR); assert Q.shape == (2, 3) and PR.shape == (3, 1)
tot = Q * PR; assert tot == M(S.TOT) == Matrix([425, R(845, 2)])
assert 40*R(11, 2) == 220 and 25*4 == 100 and 30*R(7, 2) == 105 and 35*R(11, 2) == R(385, 2) and 40*4 == 160 and 20*R(7, 2) == 70
assert tot[0] - tot[1] == R(5, 2)
# example 1
assert M(S.N) * M(S.TP) == M(S.NT) and 120*18 == 2160 and 80*12 == 960 and 150*18 == 2700 and 110*12 == 1320 and 2160 + 960 == 3120 and 2700 + 1320 == 4020
# revenue/cost/profit
RC = Q * M(S.PC); assert RC == M(S.RC) and 40*R(22, 10) == 88 and 25*R(3, 2) == R(75, 2) and 30*R(12, 10) == 36
assert 35*R(22, 10) == 77 and 40*R(3, 2) == 60 and 20*R(12, 10) == 24 and 77 + 60 + 24 == 161
assert RC[0, 0] - RC[0, 1] == R(527, 2) and RC[1, 0] - RC[1, 1] == R(523, 2)
# powers (communication matrix)
C = Matrix(S.C); assert C == C.T and all(C[i, i] == 0 for i in range(4))
assert C**2 == Matrix(S.C2) and (C**2)[0, 2] == 2   # P to R
assert C[0, 1]*C[1, 2] == 1 and C[0, 3]*C[3, 2] == 1 and C[0, 0] == 0 and C[0, 2] == 0   # A-B-C and A-D-C only
# mistakes
assert C.applyfunc(lambda v: v**2)[0, 2] == 0
# exam
F = M(S.O) * M(S.B); assert F == M(S.F) and 15*6 + 8*12 == 90 + 96 == 186 and 15*4 + 8*6 == 60 + 48 == 108
c = F * M(S.FP); assert c == Matrix([[789]]) and 186*R(5, 2) == 465 and 108*3 == 324
structure(S); print("MAT03 check: all values and anchors OK")
