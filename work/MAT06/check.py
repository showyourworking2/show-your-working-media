"""MAT06: recompute every value shown or spoken; check anchors/packaging."""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import MAT06 as S
from common_checks import structure
from sympy import Matrix as M, Rational as R, symbols, solve
F = lambda m: M([[R(x) for x in r] for r in m])
v = lambda a: M(a)
T, E = F(S.T), F(S.E)
assert [sum(T.col(i)) for i in range(2)] == [1, 1] == [sum(E.col(i)) for i in range(2)]
assert T == M([[R(8,10), R(3,10)], [R(2,10), R(7,10)]])
assert T*v(S.S0) == v(S.S1) and T*v(S.S1) == v(S.S2) and T*v(S.S2) == v(S.S3)
assert T**2 == F(S.T2) and T**2*v(S.S0) == v(S.S2)
assert [S.S0[0]-S.S1[0], S.S1[0]-S.S2[0], S.S2[0]-S.S3[0]] == [100, 50, 25]
a, b = symbols("a b")
assert solve([R(2,10)*a - R(3,10)*b, a+b-1000]) == {a: 600, b: 400}
assert T*v(S.SS) == v(S.SS)
assert all(abs(float(x) - y) < 0.01 for x, y in zip(T**20*v(S.S0), S.SS))
assert E == M([[R(9,10), R(4,10)], [R(1,10), R(6,10)]])
assert E*v(S.E0) == v(S.E1) and E*v(S.ESS) == v(S.ESS)
assert solve([R(1,10)*a - R(4,10)*b, a+b-1000]) == {a: 800, b: 200}
structure(S); print("MAT06 check: all values and anchors OK")
