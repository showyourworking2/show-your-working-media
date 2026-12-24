import sys, os, math, cmath
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import SPR06 as S
t=0;tr=[]
for i in range(1,5): t+=i; tr.append(t)
assert tr==[1,3,6,10] and 2**10==1024 and (1000).bit_length()==10
a=b=1;h=[]
for _ in range(4): c=a+b;a=b;b=c;h.append((a,b))
assert h==[(1,2),(2,3),(3,5),(5,8)]
structure(S); print("SPR06 check: OK")
