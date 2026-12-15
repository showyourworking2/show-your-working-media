"""PRB05: recompute every value shown or spoken with sympy (incl. every tree branch and leaf), and check anchors/packaging."""
import sys, os
from itertools import permutations, product
from sympy import Rational as R, symbols, solve, Eq, expand
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import PRB05 as S
from common_checks import structure


def tree_vals(p1, p2):
    """Branch probabilities -> the four path products."""
    return [p1[i] * p2[i][j] for i in range(2) for j in range(2)]


def shown(T, p1, p2, leaves, dec=False):
    """Assert the tree's displayed branch/leaf strings equal the recomputed values."""
    f = (lambda v: str(float(v)).rstrip("0")) if dec else (lambda v: f"{v.p}/{v.q}")
    assert sum(p1) == 1 and all(sum(b) == 1 for b in p2)
    assert list(T["p1"]) == [f(v) for v in p1], T["p1"]
    for i in range(2):
        for j in range(2):
            lab = T["p2"][i][j]
            if dec: assert lab == f(p2[i][j]), lab
            else: assert R(lab) == p2[i][j], lab
    for k, v in enumerate(tree_vals(p1, p2)):
        if T["leaves"][k]: assert T["leaves"][k] == f(v), (T["leaves"][k], v)
    assert sum(tree_vals(p1, p2)) == 1
    assert tree_vals(p1, p2) == [v for v in leaves]


# hook / back to the hook: 1% prevalence, detects 90%, 10% false positive
pD, pPosD, pPosN = R(1, 100), R(9, 10), R(1, 10)
p1 = (pD, 1 - pD); p2 = ((pPosD, 1 - pPosD), (pPosN, 1 - pPosN))
leaves = tree_vals(p1, p2)
assert leaves[0] == R(9, 1000) and leaves[2] == R(99, 1000)
shown(S.T_TEST, p1, p2, leaves, dec=True)
pPos = leaves[0] + leaves[2]
assert pPos == R(108, 1000)
assert leaves[0] / pPos == R(1, 12) and round(float(R(1, 12)) * 100) == 8 and R(1, 12) != pPosD

# example 1: 3 red, 2 green, with replacement
bag = "RRRGG"
pairs = list(product(range(5), repeat=2))
P = lambda a, b, ps: R(sum(bag[i] == a and bag[j] == b for i, j in ps), len(ps))
p1 = (R(3, 5), R(2, 5)); p2 = ((R(3, 5), R(2, 5)), (R(3, 5), R(2, 5)))
w = [P(a, b, pairs) for a in "RG" for b in "RG"]
assert w == tree_vals(p1, p2) == [R(9, 25), R(6, 25), R(6, 25), R(4, 25)]
shown(S.T_WITH, p1, p2, w)
assert R(3, 5) * R(2, 5) == R(6, 25) and w[1] + w[2] == R(12, 25) and 9 + 6 + 6 + 4 == 25

# example 2: without replacement
pairs = list(permutations(range(5), 2))
p2 = ((R(2, 4), R(2, 4)), (R(3, 4), R(1, 4)))
wo = [P(a, b, pairs) for a in "RG" for b in "RG"]
assert wo == tree_vals(p1, p2) == [R(3, 10), R(3, 10), R(3, 10), R(1, 10)]
shown(S.T_WITHOUT, p1, p2, wo)
assert [str(x) for x in S.T_WITHOUT["p2"][0] + S.T_WITHOUT["p2"][1]] == ["2/4", "2/4", "3/4", "1/4"]  # unsimplified on screen, "two quarters" spoken
assert R(3, 5) * R(2, 4) == R(3, 10) and R(2, 5) * R(1, 4) == R(1, 10)
assert wo[1] + wo[2] == R(3, 5) != R(12, 25)

# example 3: rain / late bus (law of total probability), reversing, mistakes
pR, pLR, pLN = R(3, 10), R(4, 10), R(1, 10)
p1 = (pR, 1 - pR); p2 = ((pLR, 1 - pLR), (pLN, 1 - pLN))
b = tree_vals(p1, p2)
assert b[0] == R(12, 100) and b[2] == R(7, 100) and 1 - pR == R(7, 10) and 1 - pLR == R(6, 10) and 1 - pLN == R(9, 10)
shown(S.T_BUS, p1, p2, b, dec=True)
pL = b[0] + b[2]
assert pL == R(19, 100)
assert b[0] / pL == R(12, 19) and round(float(R(12, 19)), 2) == 0.63 and R(12, 19) > 2 * pR
assert pLR == R(4, 10) != R(12, 19) and b[0] != pL  # mistakes

# exam: unknown branch p
p = symbols("p")
eq = Eq(R(2, 10) * p + R(5, 100) * (1 - p), R(11, 100))
assert expand(R(2, 10) * p + R(5, 100) * (1 - p)) == R(15, 100) * p + R(5, 100)
assert R(11, 100) - R(5, 100) == R(6, 100)
sol = solve(eq, p); assert sol == [R(4, 10)]
pBL = sol[0] * R(2, 10)
assert pBL == R(8, 100) and pBL / R(11, 100) == R(8, 11)
assert sol[0] * R(2, 10) + (1 - sol[0]) * R(5, 100) == R(11, 100)

# scene/packaging content sanity
assert "Next up: Discrete random variables and expected value →" in S.SCENES[-1]["els"][-1][2]
assert S.SCENES[-1]["beats"][-1].endswith("the Show Your Working study guide for your course is linked below. See you in the next one.")
assert S.YT["title"].startswith("Tree Diagrams")
for sc in S.SCENES:
    if sc.get("layout") not in ("center", "mistakes", "cards"):
        assert len(sc["els"]) <= 7, sc["label"]
structure(S)
print("PRB05 check: all values and anchors OK")
