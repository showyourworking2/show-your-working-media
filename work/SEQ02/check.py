"""SEQ02: recompute every value shown or spoken; check anchors/packaging."""
import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import SEQ02 as S
from common_checks import structure
from sympy import symbols, Rational as R, solve, expand, factor, summation, sqrt, N
n, k = symbols("n k")
Sn = lambda a, d, m: R(m, 2)*(2*a + (m - 1)*d)
brute = lambda a, d, m: sum(a + i*d for i in range(m))
# hook / theatre
assert Sn(20, 3, 25) == 1400 == brute(20, 3, 25) and 2*20 + 24*3 == 112 and R(25, 2)*112 == 1400
# pairing trick
assert sum(range(1, 101)) == 5050 == R(100*101, 2) and 1 + 100 == 101
# example 1
assert Sn(5, 4, 30) == 1890 == brute(5, 4, 30) and 29*4 == 116 and 10 + 116 == 126 and 15*126 == 1890
# example 2
assert solve(7 + (n - 1)*4 - 203, n) == [50] and 203 - 7 == 196 and 196/4 == 49
assert R(50, 2)*(7 + 203) == 5250 == sum(range(7, 204, 4)) and 25*210 == 5250
# example 3
e = expand(R(1, 2)*n*(2*3 + (n - 1)*4)); assert e == 2*n**2 + n
assert expand((2*n + 31)*(n - 15)) == 2*n**2 + n - 465
assert sorted(solve(2*n**2 + n - 465, n)) == [R(-31, 2), 15] and brute(3, 4, 15) == 465
# exam
assert 50 + 19*5 == 145 and 10*(50 + 145) == 1950 == brute(50, 5, 20)
assert expand(R(1, 2)*n*(100 + 5*(n - 1)) - 3000) * R(2, 5) == expand(n**2 + 19*n - 1200)
root = max(solve(n**2 + 19*n - 1200, n), key=lambda v: float(N(v))); assert round(float(N(root)), 1) == 26.4
assert brute(50, 5, 26) == 2925 < 3000 <= brute(50, 5, 27) == 3105 == Sn(50, 5, 27)
assert expand(2*R(1, 2)*n*(100 + 5*(n - 1))) == expand(5*n**2 + 95*n) and 2*3000 == 6000
assert round(float(N(min(solve(n**2 + 19*n - 1200, n), key=lambda v: float(N(v))))), 1) < 0
structure(S); print("SEQ02 check: all values and anchors OK")
