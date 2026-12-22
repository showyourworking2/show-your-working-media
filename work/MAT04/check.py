"""MAT04: recompute every value shown or spoken; check anchors/packaging."""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import MAT04 as S
from common_checks import structure
from sympy import S as S_, Matrix as M, Rational as R, symbols, solve, eye, linsolve
k, x, y = symbols("k x y")
# determinant + inverse, example 1
A = M(S.A1)
assert A.det() == 10 and 4*6 == 24 and 7*2 == 14
assert A.adjugate() == M([[6, -7], [-2, 4]])
assert A.inv() == M([[R(6,10), R(-7,10)], [R(-2,10), R(4,10)]])
assert [float(v) for v in A.inv()] == [0.6, -0.7, -0.2, 0.4]
assert 4*R(6,10) + 7*R(-2,10) == 1
assert A * A.inv() == eye(2)
# mistake 1: wrong-diagonal version is the negative of the inverse
assert R(1,10)*M([[-6, 7], [2, -4]]) == -A.inv()
# example 2: singular
Ak = M([[k, 6], [2, 3]])
assert Ak.det() == 3*k - 12 and solve(Ak.det(), k) == [4]
assert M([[4, 6]]) == 2*M([[2, 3]])
# hook
HA, HB = M(S.HOOK_A), M(S.HOOK_B)
assert HA.det() == 1 and HA.inv() == M([[1, -2], [-1, 3]])
assert HA.inv()*HB == M([2, 3]) and 1*12 - 2*5 == 2 and -12 + 15 == 3
assert linsolve([3*x + 2*y - 12, x + y - 5], x, y) == {(2, 3)} and 3*2 + 2*3 == 12
# B * A^-1 not defined for column B
try:
    HB * HA.inv(); raise SystemExit("BA^-1 should be undefined")
except Exception as e:
    assert "BA^-1" not in str(e)
# exam
Ek = M([[2, k], [4, 6]])
assert Ek.det() == 12 - 4*k and solve(Ek.det(), k) == [3]
assert linsolve([2*x + 3*y - 3, 4*x + 6*y - 5], x, y) == S_.EmptySet  # k = 3: no solution
E2 = M(S.EXAM_A2)
assert E2.det() == 4 and E2.inv() == R(1,4)*M([[6, -2], [-4, 2]])
assert M([[6, -2], [-4, 2]])*M(S.EXAM_B) == M([8, -2]) and 18 - 10 == 8 and -12 + 10 == -2
assert E2.inv()*M(S.EXAM_B) == M([2, R(-1,2)])
assert 2*2 + 2*R(-1,2) == 3 and 4*2 + 6*R(-1,2) == 5
structure(S); print("MAT04 check: all values and anchors OK")
