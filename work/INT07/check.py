"""INT07: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import symbols, integrate, Rational as R, sin, pi, log, N
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import INT07 as S
from common_checks import structure
x = symbols("x")
def trap(f, a, b, n):
    from sympy import sympify
    h = sympify(b - a) / n
    ys = [f.subs(x, a + i*h) for i in range(n + 1)]
    return h, ys, h/2*(ys[0] + ys[-1] + 2*sum(ys[1:-1]))
h, ys, T = trap(x**2, 0, 2, 4)
assert h == R(1, 2) and ys == [0, R(1, 4), 1, R(9, 4), 4] and T == R(11, 4)
assert R(1, 4)*(0 + R(1, 4) + 1 + R(9, 4) + 4) == R(15, 8)
assert sum(ys[1:-1]) == R(7, 2) and 4 + 7 == 11
h, ys, T = trap(1/x, 1, 3, 4)
assert h == R(1, 2) and ys == [1, R(2, 3), R(1, 2), R(2, 5), R(1, 3)] and T == R(67, 60)
assert ys[0] + ys[-1] == R(4, 3) and sum(ys[1:-1]) == R(47, 30) and 2*sum(ys[1:-1]) == R(47, 15)
assert R(4, 3) + R(47, 15) == R(67, 15) and abs(N(T) - 1.1167) < 1e-3 and abs(N(log(3)) - 1.0986) < 1e-3 and T > log(3)
h, ys, T = trap(sin(x), 0, pi, 2)
assert h == pi/2 and ys == [0, 1, 0] and T == pi/2 and T < 2 and abs(N(T) - 1.5708) < 1e-3
assert R(1, 2)*(2 + 2*(3 + 5 + 4) + 1) == R(27, 2) and 2 + 1 == 3 and 2*12 == 24
h, ys, T = trap(x**3, 0, 2, 4)
assert h == R(1, 2) and ys == [0, R(1, 8), 1, R(27, 8), 8] and T == R(17, 4) and sum(ys[1:-1]) == R(9, 2)
assert integrate(x**3, (x, 0, 2)) == 4 and T > 4
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
assert S.YT["title"].startswith("The Trapezium")
print("INT07 check: all values and anchors OK")
