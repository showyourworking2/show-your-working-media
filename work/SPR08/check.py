import sys, os, math, cmath
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import SPR08 as S
assert (9*3)%2==1 and 8-12+6==2 and 3*5-6==9 and 5*4//2==10 and 3*6-6==12 and 9<=12
assert 6*4//2==12 and 2-6+12==8
structure(S); print("SPR08 check: OK")
