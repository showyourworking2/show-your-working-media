import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import FIN17 as S
F = lambda r, n: ((1+r)**n-1)/r
P = lambda r, n: (1-(1+r)**-n)/r
assert [round(F(r,n),3) for n in (4,8,12) for r in (.01,.015,.02)]==[4.060,4.091,4.122,8.286,8.433,8.583,12.683,13.041,13.412]
assert [round(P(r,n),3) for n in (4,8,12) for r in (.01,.015,.02)]==[3.902,3.854,3.808,7.652,7.486,7.325,11.255,10.908,10.575]
assert round(500*13.412,2)==6706 and round(10000/8.433,2)==1185.82 and round(15000/11.255,2)==1332.74
assert round(20000/10.575,2)==1891.25 and round(12*1891.25,2)==22695
structure(S); print("FIN17 check: OK")
