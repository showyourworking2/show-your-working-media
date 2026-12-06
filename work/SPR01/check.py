"""SPR01: recompute every value shown or spoken with sympy, and check anchors/packaging."""
import sys, os
from sympy import isprime, factorint, symbols, expand, sqrt, Rational, primerange, prod
sys.path[:0] = [os.path.join(os.path.dirname(__file__), "../../engine"), os.path.join(os.path.dirname(__file__), "../../specs")]
import SPR01 as S
a, b, k, n, c = symbols("a b k n c", integer=True)
# direct proof
assert expand((2*a + 1) + (2*b + 1)) == expand(2*(a + b + 1)) == 2*a + 2*b + 2
# converse / contrapositive example
assert all(m % 2 == 0 for m in range(-100, 101) if m % 4 == 0)          # 4 | n => n even
assert 6 % 2 == 0 and 6 % 4 != 0                                        # converse fails at 6
assert all(m % 4 != 0 for m in range(-101, 102) if m % 2 == 1)          # n odd => 4 does not divide n
# counterexample
f = lambda m: m*m + m + 41
assert [f(1), f(2), f(3)] == [43, 47, 53] and all(isprime(f(m)) for m in range(1, 40))
assert 40**2 == 1600 and f(40) == 1681 == 41**2 and not isprime(1681)
# contrapositive proof
assert expand((2*k + 1)**2) == 4*k**2 + 4*k + 1 == expand(2*(2*k**2 + 2*k) + 1)
# root 2
assert not sqrt(2).is_rational
assert expand((2*c)**2) == 4*c**2 and expand(4*c**2 / 2) == 2*c**2
# primes
P = list(primerange(2, 14)); assert P == [2, 3, 5, 7, 11, 13]
N = prod(P) + 1; assert N == 30031 and factorint(N) == {59: 1, 509: 1} and not isprime(N)
assert all(N % p == 1 for p in P)
# exam
assert expand(3*(2*k) + 2) == 6*k + 2 == expand(2*(3*k + 1))
assert all((3*m + 2) % 2 == 0 for m in range(-50, 51, 2))
# anchors and packaging
for si, sc in enumerate(S.SCENES):
    for (bi, kind, html, at, extra) in sc["els"]:
        assert bi < len(sc["beats"]), (si, bi)
        if at: assert at in sc["beats"][bi], (si, bi, at)
    if sc.get("right"): assert sc["right_at"] in sc["beats"][sc["right_beat"]], si
    if "pause" in sc: assert "Pause the video" in sc["beats"][sc["pause"]]
assert 7 <= len(S.SCENES) <= 10
assert len(S.YT["chapters"]) == len(S.SCENES)
assert len(S.YT["title"]) <= 60, len(S.YT["title"])
assert "<" not in S.YT["hook"] and ">" not in S.YT["hook"]
assert len(S.THUMB["title_a"] + S.THUMB["title_b"]) <= 22 and len(S.THUMB["stamp_small"]) <= 10
words = sum(len(b.split()) for sc in S.SCENES for b in sc["beats"]); print("words", words, "≈ min", round(words / 150, 1))
print("SPR01 check: all values and anchors OK")
