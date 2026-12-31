import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import SMA02 as S
R = Rational; z = lambda e: simplify(e) == 0
x, u, t = symbols("x u t", real=True)
M = lambda *r: Matrix(r); r3 = sqrt(3); X, Y = symbols("X Y")
Rot = M([R(1,2), -r3/2], [r3/2, R(1,2)]); im = (Rot*Matrix([2, 4])).applyfunc(expand)
assert im == Matrix([1-2*r3, r3+2]) and expand((1-2*r3)**2) == 13-4*r3 and expand((2+r3)**2) == 7+4*r3 and 2**2+4**2 == 20
Q, F = M([0, -1], [1, 0]), M([0, 1], [1, 0]); assert Q*F == M([-1, 0], [0, 1]) and F*Q == M([1, 0], [0, -1]) and Q.det() == 1 and F*Matrix([2, 5]) == Matrix([5, 2])
A = M([3, 1], [1, 2]); assert A.det() == 5 and A.inv() == M([2, -1], [-1, 3])/5 and A.inv()*Matrix([10, 5]) == Matrix([3, 1])
T = M([1, 0], [0, -1])*M([1, 2], [0, 1]); assert T == M([1, 2], [0, -1])
for a in (0, 1, -4, R(7, 3)):
    p = T*Matrix([a, a+1]); assert p[1] == -R(1, 3)*(p[0]+1)
assert T.inv()*Matrix([X, Y]) == Matrix([X+2*Y, -Y]) and S.tri(((0, -1), (1, 0)))[2] == (-1.5, 3)
structure(S); print("SMA02 check: OK")
C = M([0, 1], [-1, 0]); assert C*F == M([1, 0], [0, -1]) and F*C == M([-1, 0], [0, 1])
th = pi/4; assert M([cos(2*th), sin(2*th)], [sin(2*th), -cos(2*th)]) == F
print("SMA02 extra: OK")
