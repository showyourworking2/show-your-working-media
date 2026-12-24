import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import SPR09 as S
assert math.ceil(30/12)==3 and sum(1 for n in range(1,101) if n%2==0 or n%5==0)==60
assert sum(1 for n in range(1,101) if n%2==0 or n%3==0 or n%5==0)==74 and (100//6,100//10,100//15,100//30)==(16,10,6,3)
assert math.comb(5,2)==math.comb(4,1)+math.comb(4,2)==10
assert 12*3+1==37 and sum(1 for n in range(1,201) if n%3==0 or n%7==0)==85 and (200//3,200//7,200//21)==(66,28,9)
structure(S); print("SPR09 check: OK")
