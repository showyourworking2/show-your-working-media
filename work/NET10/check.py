import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
from itertools import combinations
import NET10 as S
R = Rational
def cuts(E, s, t):
    V = {v for e in E for v in e[:2]}; r = {}
    for k in range(len(V) - 1):
        for X in combinations(sorted(V - {s, t}), k):
            A = {s, *X}; r["".join(sorted(A))] = sum(e[3] for e in E if e[0] in A and e[1] not in A)
    return r
def flow(E, s, t):
    c = {}
    for a, b, _, w in E: c[a, b] = c.get((a, b), 0) + w; c.setdefault((b, a), 0)
    f = 0
    while 1:
        P, q = {s: None}, [s]
        for u in q:
            for (a, b), w in c.items():
                if a == u and w > 0 and b not in P: P[b] = u; q.append(b)
        if t not in P: return f
        p, v = [], t
        while P[v] is not None: p.append((P[v], v)); v = P[v]
        m = min(c[e] for e in p); f += m
        for a, b in p: c[a, b] -= m; c[b, a] += m
def up(E, x, d): return [(a, b, z, w + d * (a + b == x)) for a, b, z, w in E]
c = cuts(S.ED, "S", "T"); assert (c["S"], c["AS"], c["ABCS"], c["ABCDS"], c["ABS"]) == (18, 16, 16, 17, 13) and min(c.values()) == 13 == flow(S.ED, "S", "T") and sorted(c.values())[1] == 16
assert flow(up(S.ED, "SA", 4), "S", "T") == 13 and flow(up(S.ED, "AC", 4), "S", "T") == 16 and cuts(up(S.ED, "AC", 4), "S", "T")["ABS"] == 17
d = cuts(S.XE, "W", "T"); assert d["ABDW"] == 11 == min(d.values()) == flow(S.XE, "W", "T") and d["W"] == 14 and d["ABW"] == 13 and d["ABCDW"] == 14
g = up(S.XE, "DT", 3); assert flow(g, "W", "T") == 13 and cuts(g, "W", "T")["ABDW"] == 14 and cuts(g, "W", "T")["ABW"] == 13
structure(S); print("NET10 check: OK")
