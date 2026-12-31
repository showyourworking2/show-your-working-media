import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import SPR03 as S
R = Rational; z0 = lambda e: simplify(e) == 0
a, b, c, k = symbols("a b c k", positive=True); x = symbols("x", positive=True)
assert expand((a-b)**2 - (a**2-2*a*b+b**2)) == 0
assert expand(((a-b)**2+(b-c)**2+(c-a)**2)/2 - (a**2+b**2+c**2-a*b-b*c-c*a)) == 0
assert z0((sqrt(a)-sqrt(b))**2 - (a - 2*sqrt(a*b) + b)); assert [s+1/s for s in (R(1), R(1, 2), R(10))] == [2, R(5, 2), R(101, 10)]
f = 4*x+9/x; assert solve(diff(f, x), x) == [R(3, 2)] and f.subs(x, R(3, 2)) == 12 and 2*sqrt(36) == 12 and z0(4*x*9/x-36)
assert 2**5 == 32 > 25 and all(2**n > n**2 for n in range(5, 60)) and expand(2*k**2-(k+1)**2-(k**2-2*k-1)) == 0 and expand((k-1)**2-2-(k**2-2*k-1)) == 0 and 16-2 == 14
assert not 2**4 > 4**2 and not 2**3 > 3**2
assert z0(x+1/x-2-(x-1)**2/x) and -1+1/R(-1) == -2
assert z0(a/b+b/a-2-(a-b)**2/(a*b)) and z0((a+b)*(1/a+1/b)-(2+a/b+b/a)) and ((a+b)*(1/a+1/b)).subs(b, a).simplify() == 4
structure(S); print("SPR03 check: OK")
