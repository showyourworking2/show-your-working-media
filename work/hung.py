"""Hungarian algorithm with every stage kept, plus brute force (used by the NET11 check)."""
from itertools import permutations, combinations
def brute(M, best=min):
    n = len(M); t = {p: sum(M[i][p[i]] for i in range(n)) for p in permutations(range(n))}
    b = best(t.values()); return b, [p for p in t if t[p] == b]
def red(M):
    R = [[x - min(r) for x in r] for r in M]; c = [min(x) for x in zip(*R)]
    return R, [[x - c[j] for j, x in enumerate(r)] for r in R]
def cover(M):
    """Every minimum set of lines covering the zeros: (rows, cols)."""
    n = len(M); L = [("r", i) for i in range(n)] + [("c", i) for i in range(n)]
    for k in range(n + 1):
        ok = [s for s in combinations(L, k) if all(M[i][j] or ("r", i) in s or ("c", j) in s for i in range(n) for j in range(n))]
        if ok: return ok
def adjust(M, s):
    n = len(M); cv = lambda i, j: (("r", i) in s) + (("c", j) in s)
    m = min(M[i][j] for i in range(n) for j in range(n) if not cv(i, j))
    return m, [[M[i][j] + (0 if cv(i, j) == 1 else -m if cv(i, j) == 0 else m) for j in range(n)] for i in range(n)]
