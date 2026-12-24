import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import FIN14 as S
P = lambda r, n: (1-(1+r)**-n)/r
assert round(1000/1.05,2)==952.38 and round(1000/1.05**2,2)==907.03 and round(1000/1.05**3,2)==863.84 and round(1000*P(.05,3),2)==2723.25
assert round(2000*P(.005,300),2)==310413.73 and round(600000-310413.73,2)==289586.27
assert round(P(.004,240),3)==154.093 and round(400000/P(.004,240),2)==2595.83
assert math.ceil(math.log(2)/math.log(1.005))==139 and round(math.log(2)/math.log(1.005),2)==138.98
assert round(18000/P(.006,48),2)==432.70 and round(48*432.70,2)==20769.60
structure(S); print("FIN14 check: OK")
