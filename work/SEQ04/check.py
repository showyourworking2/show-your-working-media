"""SEQ04: recompute every value shown or spoken; check anchors/packaging."""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import SEQ04 as S
from common_checks import structure
from sympy import symbols, Rational as R, simplify, summation, oo, log, nsimplify, limit, expand
n, k, a, r = symbols("n k a r")
# derivation
for rv in (R(1, 2), 2, 3, R(-1, 2)):
    for m in range(1, 12): assert sum(a*rv**i for i in range(m)) - a*(1 - rv**m)/(1 - rv) == 0 or simplify(sum(a*rv**i for i in range(m)) - a*(1 - rv**m)/(1 - rv)) == 0
assert simplify(a*(1 - r**n)/(1 - r) - a*(r**n - 1)/(r - 1)) == 0
assert expand((sum(a*r**i for i in range(5))) * (1 - r)) == expand(a - a*r**5)
gs = lambda a_, r_, m: sum(a_*r_**i for i in range(m))
# example 1
assert R(6, 3) == 2 and 2**10 == 1024 and 3*(2**10 - 1) == 3*1023 == 3069 == gs(3, 2, 10)
# example 2
assert 2*(3**n - 1)/(3 - 1) - (3**n - 1) == 0 or simplify(2*(3**n - 1)/(3 - 1) - (3**n - 1)) == 0
assert 2186 + 1 == 2187 == 3**7 and gs(2, 3, 7) == 2186 and simplify(log(2187)/log(3)) == 7
# limiting sum
sinf = lambda a_, r_: summation(a_*r_**k, (k, 0, oo))
assert R(-6, 12) == R(-1, 2) and 1 - R(-1, 2) == R(3, 2) and 12 / R(3, 2) == 8 and sinf(12, R(-1, 2)) == 8
assert 12*R(-1, 2)**3 == R(-3, 2)   # the fourth term is -1.5
# recurring decimal
assert sinf(R(27, 100), R(1, 100)) == R(27, 99) == R(3, 11) and R(27, 100)/R(99, 100) == R(27, 99)
assert R(27, 100)*R(1, 100) == R(27, 10000)
# back to 0.999...
assert sinf(R(9, 10), R(1, 10)) == 1 and R(9, 10)/(1 - R(1, 10)) == 1
# mistakes
assert R(3, 1 - 2) == -3 and 12/(1 - R(1, 2)) == 24 and 12/(1 + R(1, 2)) == 8
# exam
h = R(6, 10)
assert 10*h == 6 and 10*h**2 == R(36, 10) and 10*h**3 == R(216, 100)   # 6, 3.6, 2.16
assert sinf(6, h) == 15 and R(6, 1)/(1 - h) == 15 and 1 - h == R(4, 10)
assert 10 + 2*15 == 40 and 10 + 2*sinf(6, h) == 40
structure(S); print("SEQ04 check: all values and anchors OK")
