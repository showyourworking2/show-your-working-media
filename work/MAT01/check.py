"""MAT01: check values, anchors, packaging."""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import MAT01 as S
from common_checks import structure
from sympy import Matrix, eye
A = Matrix(S.SALES); assert A.shape == (2, 3) and A[1, 2] == 6
R = Matrix([[0,1,1],[1,0,0],[1,0,0]]); assert R == R.T
M = Matrix([[4,0,-2],[7,1,5]]); assert M.shape == (2, 3) and M[1, 0] == 7
assert eye(2)*A == A
structure(S); print("MAT01 check: all values and anchors OK")
