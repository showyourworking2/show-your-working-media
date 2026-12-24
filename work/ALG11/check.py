import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import ALG11 as S
assert round(2000*1.05**20) == 5307 and 200*1.5**3 == 675 and 200*1.5**2 == 450 and round(30000*0.85**4) == 15660
assert 500*2**3 == 4000 and 500*2**24 > 8e9 and 2*3**2 == 18
assert round(1200*.9**6) == 638 and round(1200*.9**7) == 574 and 1200*.9**6 > 600 > 1200*.9**7
structure(S); print("ALG11 check: OK")
