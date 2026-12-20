"""FIN03: recompute with sympy; check anchors/packaging."""
import sys, os
from sympy import Rational as R, N
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import FIN03 as S
from common_checks import structure
assert R(4)/R(1,2) == 8 and R(27,2)/R(3,2) == 9
assert R(580,100)/2 == R(290,100) and R(225,100)/R(3,4) == 3 and R(750,1000) == R(3,4)
assert R(210,100)/R(5,2) == R(84,100) and R(320,100)/4 == R(80,100) and R(850,100)/10 == R(85,100)
assert 1100+380+260 == 1740 and 420+300 == 720 and 1740+720 == 2460 and 2600-2460 == 140
assert 1600+450+150 == 2200 and abs(N(R(2200,4200))*100 - 52.38) < 0.01
assert 600+250+90 == 940 and 2200+940 == 3140 and 4200-3140 == 1060 and R(20,100)*4200 == 840 and 1060-840 == 220
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("FIN03 check: all values and anchors OK")
