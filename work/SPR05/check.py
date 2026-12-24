import sys, os, math, cmath
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import SPR05 as S
import itertools
for a,b in itertools.product([False,True],repeat=2):
    assert ((a and b) or (a and not b))==a
    assert (not (a or b))==((not a) and (not b))
    assert ((a and b) or (a and not b) or ((not a) and b))==(a or b)
    assert (a or ((not a) and b))==((a or not a) and (a or b))
    assert ((not a) or b)==((not (not b)) or (not a))
structure(S); print("SPR05 check: OK")
