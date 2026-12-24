"""ALG09: recompute every value shown or spoken; check anchors/packaging."""
import sys, os, itertools
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import ALG09 as S
from common_checks import structure
from sympy import symbols, Eq, solve, Rational as R
x, y = symbols("x y")

def vertices(cons):
    """cons: list of (a, b, c, sense) meaning a x + b y (<= or >=) c. Returns feasible vertices."""
    out = set()
    for (a1, b1, c1, _), (a2, b2, c2, _) in itertools.combinations(cons, 2):
        s = solve([Eq(a1*x + b1*y, c1), Eq(a2*x + b2*y, c2)], [x, y], dict=True)
        if len(s) != 1 or len(s[0]) != 2: continue
        px, py = s[0][x], s[0][y]
        if all((a*px + b*py <= c) if sn == "<=" else (a*px + b*py >= c) for a, b, c, sn in cons): out.add((px, py))
    return out
nn = [(1, 0, 0, ">="), (0, 1, 0, ">=")]
# idea: 2x + y <= 16 intercepts, origin test
assert solve(Eq(2*0 + y, 16), y) == [16] and solve(Eq(2*x, 16), x) == [8] and 0 <= 16
# example 1
v1 = vertices([(1, 1, 6, "<="), (1, 0, 4, "<=")] + nn); assert v1 == {(0, 0), (4, 0), (4, 2), (0, 6)}
P1 = {p: 3*p[0] + 2*p[1] for p in v1}; assert P1 == {(0, 0): 0, (4, 0): 12, (4, 2): 16, (0, 6): 12} and max(P1.values()) == 16
# example 2 (unbounded up-right; positive costs so min at a vertex)
v2 = vertices([(1, 1, 5, ">="), (1, 3, 9, ">=")] + nn); assert v2 == {(9, 0), (0, 5), (3, 2)}
C2 = {p: 4*p[0] + 6*p[1] for p in v2}; assert C2 == {(9, 0): 36, (0, 5): 30, (3, 2): 24} and min(C2.values()) == 24
assert not (0 + 0 >= 5)
# hook / back to hook
v3 = vertices([(2, 3, 24, "<="), (2, 1, 16, "<=")] + nn); assert v3 == {(0, 0), (8, 0), (6, 4), (0, 8)}
P3 = {p: 40*p[0] + 50*p[1] for p in v3}; assert P3 == {(0, 0): 0, (8, 0): 320, (0, 8): 400, (6, 4): 440}
assert max(P3, key=P3.get) == (6, 4) and 40*6 == 240 and 50*4 == 200
assert (24 - 16) == 8 and 2*6 + 4 == 16
# exam
v4 = vertices([(1, 1, 10, "<="), (3, 1, 18, "<="), (0, 1, 8, "<=")] + nn); assert v4 == {(0, 0), (6, 0), (4, 6), (2, 8), (0, 8)}
P4 = {p: 20*p[0] + 15*p[1] for p in v4}; assert P4 == {(0, 0): 0, (6, 0): 120, (4, 6): 170, (2, 8): 160, (0, 8): 120}
assert max(P4, key=P4.get) == (4, 6) and 18 - 10 == 8 and 20*4 == 80 and 15*6 == 90 and 20*2 == 40 and 15*8 == 120
structure(S); print("ALG09 check: all values and anchors OK")
