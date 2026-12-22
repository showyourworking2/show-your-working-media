"""MAT02: recompute values; check anchors/packaging."""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import MAT02 as S
from common_checks import structure
from sympy import Matrix as M
A, B = M(S.A), M(S.B)
assert A.multiply_elementwise(B) == M([[5,12],[21,32]]) and A+B == M([[6,8],[10,12]]) and B-A == M([[4,4],[4,4]]) and 3*A == M([[3,6],[9,12]])
assert A*B == M([[19,22],[43,50]]) and B*A == M([[23,34],[31,46]])
assert M([[12,8,5],[9,14,6]])*M([5,4,3]) == M([107,119])
assert M([[2,1],[0,3]])*M([4,5]) == M([13,15])
structure(S); print("MAT02 check: all values and anchors OK")
