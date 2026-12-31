import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
from itertools import combinations
import NET09 as S
R = Rational
P = lambda d: {"ACE": d["A"]+d["C"]+d["E"], "BDE": d["B"]+d["D"]+d["E"], "ADE": d["A"]+d["D"]+d["E"]}
D = dict(A=4, B=6, C=5, D=2, E=4); p = P(D); assert p == {"ACE": 13, "BDE": 12, "ADE": 10} and max(P({**D, "C": 2}).values()) == 12 and P({**D, "C": 2})["ACE"] == 10
def best(D, P, lim, cost, T):
    from itertools import product
    return min(sum(x*cost[k] for k, x in zip(lim, xs)) for xs in product(*[range(v+1) for v in lim.values()]) if max(P({**D, **{k: D[k]-x for k, x in zip(lim, xs)}}).values()) <= T)
assert best(D, P, dict(B=1, C=3, E=1), dict(B=250, C=200, E=500), 11) == 650 and best(D, P, dict(B=1, C=3, E=1), dict(B=250, C=200, E=500), 12) == 200
Q = lambda d: {"PRT": d["P"]+d["R"]+d["T"], "QS": d["Q"]+d["S"], "PS": d["P"]+d["S"]}
X = dict(P=3, Q=5, R=4, S=6, T=5); assert Q(X) == {"PRT": 12, "QS": 11, "PS": 9} and 12-6-max(3, 5) == 1 and best(X, Q, dict(Q=1, R=2, T=2), dict(Q=150, R=300, T=400), 10) == 750
est = dict(A=0, B=0, C=4, D=max(4, 6), E=max(9, 8)); lf = dict(E=13, C=9, D=9, A=min(9-5, 9-2), B=9-2)
assert all(S.ROWS[i][1:4] == (est[n], est[n]+D[n], lf[n]) for i, n in enumerate("ACEBD")) and [n for n in D if est[n] <= 5 < est[n]+D[n]] == ["B", "C"]
structure(S); print("NET09 check: OK")
