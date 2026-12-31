import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import STA18 as S
R = Rational
x, y, r, h, t = symbols("x y r h t", positive=True)
assert 124+56+20 == 200 and [R(v, 200) for v in (124, 56, 20)] == [R(62, 100), R(28, 100), R(1, 10)] and 450*R(1, 10) == 45
n = sum(i+j == 7 for i in range(1, 7) for j in range(1, 7)); assert n == 6 and 180*R(n, 36) == 30
from itertools import permutations
m = "RRRRRBBB"; p = list(permutations(range(8), 2)); assert R(sum(m[a] != m[b] for a, b in p), len(p)) == R(15, 28) == 2*R(5, 8)*R(3, 7) and R(5, 8)*R(3, 7) == R(15, 56) and round(15/28, 2) == .54
assert 300*R(1, 6) == 50 and round(68/300, 2) == .23 and round(1/6, 2) == .17 and 12*R(1, 6) == 2 and 3/12 == .25 and 18/math.sqrt(300*5/36) > 2.5 and 1/math.sqrt(12*5/36) < 1
g = R(204, 240); assert g == R(85, 100) and 600*g == 510 and 2*g*(1-g) == R(255, 1000) and 1-(1-g)**2 == R(9775, 10000) and 400*(1-(1-g)**2) == 391
structure(S); print("STA18 check: OK")
