import sys, os, math, cmath
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import SPR02 as S
p=lambda n:all(n%d for d in range(2,int(n**.5)+1))
assert all(p(n*n-n+41) for n in range(1,41)) and 41*41-41+41==41**2
assert all(sum(range(1,n+1))==n*(n+1)//2 and (7**n-1)%6==0 and sum(range(1,2*n,2))==n*n for n in range(1,30))
structure(S); print("SPR02 check: OK")
