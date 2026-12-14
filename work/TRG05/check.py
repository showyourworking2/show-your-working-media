"""TRG05: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import pi, Rational as R, sin, cos, tan, sec, sqrt, simplify, symbols, acos, trigsimp, expand
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import TRG05 as S
from common_checks import structure
t, a = symbols("theta a", real=True)
z = lambda e: simplify(e) == 0
# Pythagorean identity and rearrangements
assert z(sin(t)**2 + cos(t)**2 - 1) and z(sin(t)**2 - (1 - cos(t)**2)) and z(cos(t)**2 - (1 - sin(t)**2))
assert z((sin(t)**2 + cos(t)**2) / cos(t)**2 - (tan(t)**2 + 1)) and z(tan(t)**2 + 1 - sec(t)**2)
# symmetry table
for ang, s_, c_, t_ in ((pi - t, sin(t), -cos(t), -tan(t)), (pi + t, -sin(t), -cos(t), tan(t)), (-t, -sin(t), cos(t), -tan(t)), (2 * pi - t, -sin(t), cos(t), -tan(t))):
    assert z(sin(ang) - s_) and z(cos(ang) - c_) and z(tan(ang) - t_), ang
# complementary
assert z(sin(pi / 2 - t) - cos(t)) and z(cos(pi / 2 - t) - sin(t))
assert sin(pi / 3) == cos(pi / 6) == sqrt(3) / 2 and pi / 3 + pi / 6 == pi / 2
# example 1 (sin a = 0.3)
A = acos(sqrt(1 - R(3, 10)**2))  # an angle with sin A = 0.3
assert z(sin(A) - R(3, 10))
assert z(sin(pi - A) - R(3, 10)) and z(sin(pi + A) + R(3, 10)) and z(sin(-A) + R(3, 10)) and z(cos(pi / 2 - A) - R(3, 10))
# example 2
th = acos(R(-5, 13)); assert pi / 2 < th < pi
assert 1 - R(25, 169) == R(144, 169) and R(-5, 13)**2 == R(25, 169) and sqrt(R(144, 169)) == R(12, 13)
assert z(sin(th) - R(12, 13)) and z(tan(th) + R(12, 5)) and R(12, 13) / R(-5, 13) == R(-12, 5)
# back to hook
e = (1 - cos(t)**2) / (sin(t) * cos(t))
assert z(e - sin(t)**2 / (sin(t) * cos(t))) and z(e - tan(t))
# mistakes
assert sin(pi / 4) + cos(pi / 4) == sqrt(2) and sqrt(2) != 1
th2 = pi - acos(R(4, 5))  # Q2 angle with sin = 3/5
assert z(sin(th2) - R(3, 5)) and z(cos(th2) + R(4, 5)) and pi / 2 < th2 < pi
# exam proof
L = sin(t) / (1 - cos(t)); Rhs = (1 + cos(t)) / sin(t)
assert z(L - Rhs)
assert expand((1 - cos(t)) * (1 + cos(t))) == 1 - cos(t)**2
step = sin(t) * (1 + cos(t)) / sin(t)**2
assert z(L * (1 + cos(t)) / (1 + cos(t)) - sin(t) * (1 + cos(t)) / (1 - cos(t)**2)) and z(step - Rhs)
for v in (pi / 3, pi / 6, 2 * pi / 3, R(1, 2)):
    assert abs(float(L.subs(t, v) - Rhs.subs(t, v))) < 1e-12
structure(S)
print("TRG05 check: all values and anchors OK")
