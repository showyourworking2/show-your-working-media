import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import TRI02 as S
assert 130-40==90 and math.hypot(6,8)==10 and round(math.degrees(math.atan(8/6)),1)==53.1 and round(40+math.degrees(math.atan(8/6)))==93
assert round(5*math.cos(math.radians(60)),2)==2.5 and round(5*math.sin(math.radians(60)),2)==4.33
assert math.hypot(12,5)==13 and round(math.degrees(math.atan(5/12)),1)==22.6 and round(70+math.degrees(math.atan(5/12)))==93
structure(S); print("TRI02 check: OK")
