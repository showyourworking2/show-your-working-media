"""TRG06: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import pi, Rational as R, sin, cos, tan, sqrt, simplify, symbols, expand, nsimplify, N, asin, acos, deg
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import TRG06 as S
from common_checks import structure
A, B, x, y = symbols("A B x y", real=True)
z = lambda e: simplify(e) == 0
d = lambda n: n * pi / 180
# identities
assert z(sin(A + B) - (sin(A)*cos(B) + cos(A)*sin(B))) and z(sin(A - B) - (sin(A)*cos(B) - cos(A)*sin(B)))
assert z(cos(A + B) - (cos(A)*cos(B) - sin(A)*sin(B))) and z(cos(A - B) - (cos(A)*cos(B) + sin(A)*sin(B)))
assert z((tan(A + B) - (tan(A) + tan(B)) / (1 - tan(A)*tan(B))).rewrite(sin))
assert z((tan(A - B) - (tan(A) - tan(B)) / (1 + tan(A)*tan(B))).rewrite(sin))
assert z((sin(A)*cos(B) + cos(A)*sin(B)) / (cos(A)*cos(B)) - (tan(A) + tan(B)).rewrite(sin))
# hook
wrong = sin(d(45)) + sin(d(30)); assert z(wrong - (sqrt(2) + 1) / 2) and round(float(wrong), 2) == 1.21 and wrong > 1
ans = (sqrt(6) + sqrt(2)) / 4
# example 1
assert z(cos(d(15)) - (cos(d(45))*cos(d(30)) + sin(d(45))*sin(d(30))))
assert z(sqrt(2)/2*sqrt(3)/2 + sqrt(2)/2*R(1, 2) - (sqrt(6)/4 + sqrt(2)/4)) and z(cos(d(15)) - ans)
# example 2
assert pi/12 == pi/3 - pi/4 and R(4, 12) - R(3, 12) == R(1, 12)
t = (sqrt(3) - 1) / (1 + sqrt(3)); assert z((tan(pi/3) - tan(pi/4)) / (1 + tan(pi/3)*tan(pi/4)) - t)
assert z(expand((sqrt(3) - 1)**2) - (4 - 2*sqrt(3))) and (sqrt(3) + 1)*(sqrt(3) - 1) == 2 or expand((sqrt(3)+1)*(sqrt(3)-1)) == 2
assert z(t - (4 - 2*sqrt(3)) / 2) and z(tan(pi/12) - (2 - sqrt(3)))
# back to hook
assert z(sin(d(75)) - ans) and round(float(ans), 3) == 0.966 and z(sin(d(75)) - cos(d(15)))
# example 3
sA, cB = R(3, 5), R(5, 13); cA, sB = sqrt(1 - sA**2), sqrt(1 - cB**2); assert cA == R(4, 5) and sB == R(12, 13)
sAB, cAB = sA*cB + cA*sB, cA*cB - sA*sB
assert sA*cB == R(15, 65) and cA*sB == R(48, 65) and sAB == R(63, 65) and cA*cB == R(20, 65) and sA*sB == R(36, 65) and cAB == R(-16, 65)
a_, b_ = asin(sA), acos(cB); s = float(deg(a_ + b_)); assert 90 < s < 180
assert z(sin(a_ + b_) - sAB) and z(cos(a_ + b_) - cAB)
# mistakes
m1 = sin(d(30)) + sin(d(60)); assert sin(d(90)) == 1 and z(m1 - (1 + sqrt(3)) / 2) and round(float(m1), 2) == 1.37
assert cos(d(90)) == 0 and z(cos(d(45))**2 - sin(d(45))**2) and cos(d(45))**2 + sin(d(45))**2 == 1 and cos(d(45))**2 == R(1, 2)
assert sin(d(30))*cos(d(60)) == R(1, 4) and z(cos(d(30))*sin(d(60)) - R(3, 4))
# exam proof, line by line
X, Y = symbols("X Y")  # X = sin x, Y = sin y
l1 = (sin(x)*cos(y) + cos(x)*sin(y)) * (sin(x)*cos(y) - cos(x)*sin(y)); assert z(sin(x + y)*sin(x - y) - l1)
l2 = sin(x)**2*cos(y)**2 - cos(x)**2*sin(y)**2; assert z(expand(l1) - l2)
l3 = sin(x)**2*(1 - sin(y)**2) - (1 - sin(x)**2)*sin(y)**2; assert z(l2 - l3)
l4 = sin(x)**2 - sin(x)**2*sin(y)**2 - sin(y)**2 + sin(x)**2*sin(y)**2; assert expand(l3 - l4) == 0
assert expand(l4 - (sin(x)**2 - sin(y)**2)) == 0
structure(S); print("TRG06 check: all values and anchors OK")
