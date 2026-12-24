import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import ALG12 as S
h = lambda t: -5*t*t + 20*t + 1
assert [h(t) for t in range(5)] == [1, 16, 21, 16, 1]
p = lambda x: -2*x*x + 40*x - 150
assert p(5) == 0 == p(15) and p(10) == 50 == max(p(x) for x in range(21))
assert max(x*(20-x) for x in range(21)) == 100 == 10*10
w = lambda x: -x*x + 6*x
assert w(0) == 0 == w(6) and w(3) == 9 and w(5.5) == 2.75
structure(S); print("ALG12 check: OK")
