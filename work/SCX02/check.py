import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import SCX02 as S
R = Rational; z0 = lambda e: simplify(e) == 0
s3 = sqrt(3)
for z, m, t in [(1+s3*I, 2, pi/3), (-2*s3-2*I, 4, -5*pi/6), (-1+I, sqrt(2), 3*pi/4), (2-2*s3*I, 4, -pi/3), (-1-I, sqrt(2), -3*pi/4), (1-I, sqrt(2), -pi/4)]:
    assert z0(Abs(z)-m) and z0(arg(z)-t), z
assert arg(-3) == pi and arg(-2*I) == -pi/2 and atan(-1) == -pi/4 and atan(1/s3) == pi/6 and atan(s3) == pi/3 and pi/6-pi == -5*pi/6
z, w = 3+I, 1+2*I; assert z+w == 4+3*I and expand(z-w) == 2-I and Abs(2-I) == sqrt(5) and conjugate(z) == 3-I and Abs(z) == Abs(conjugate(z)) and z0(arg(z)+arg(conjugate(z)))
z = 2-2*s3*I; assert expand(z+conjugate(z)) == 4 and expand(z-conjugate(z)) == -4*s3*I and Abs(-4*s3*I) == 4*s3
assert Abs(3-4*I) == 5 and expand(3**2+(-4*I)**2) == -7 and 5*pi/4-2*pi == -3*pi/4
structure(S); print("SCX02 check: OK")
