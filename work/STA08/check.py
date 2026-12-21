"""STA08: recompute with sympy; check tables, anchors, packaging."""
import sys, os
from sympy import *
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
D = lambda s: Rational(str(s))
import re
import STA08 as S
pc = lambda a, b: Rational(a, b) * 100
def rows(i):
    return [[re.sub("<.*?>", "", c) for c in re.findall(r"<t[hd]>(.*?)</t[hd]>", r)] for r in re.findall(r"<tr>(.*?)</tr>", S.SCENES[i]["right"])]
for i in (1, 2, 3, 4, 5, 7):                       # every table: columns add to the total row; Total column adds across
    R = rows(i); body = [[int(v) for v in r[1:]] for r in R[1:]]
    for k in range(len(body[0])): assert sum(b[k] for b in body[:-1]) == body[-1][k], (i, k)
    if R[0][-1] == "Total":
        for b in body: assert sum(b[:-1]) == b[-1], i
# hook
assert pc(36, 90) == 40 and pc(27, 45) == 60 and 90 == 2 * 45 and 36 + 27 == 63 and round(pc(36, 63)) == 57
# ex 1
assert 200 - 120 == 80 and 118 - 78 == 40 and 120 - 78 == 42 and 80 - 40 == 40 and pc(78, 120) == 65 and pc(40, 80) == 50
# ex 2
assert pc(12, 100) == 12 and pc(6, 48) == D("12.5")
# exam
assert pc(45, 60) == 75 and pc(54, 90) == 60
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("STA08 check: all values and anchors OK")
