import sys, os, math, cmath
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import STR04 as S
pi=math.pi
assert abs(math.asin(math.sin(5*pi/6))-pi/6)<1e-9 and abs(math.acos(-0.5)-2*pi/3)<1e-9 and abs(math.cos(math.asin(0.6))-0.8)<1e-9
assert abs(2*math.asin(0-1)+pi)<1e-9 and abs(2*math.asin(2-1)-pi)<1e-9
assert abs(3*math.acos(2*0.5))<1e-9 and abs(3*math.acos(2*-0.5)-3*pi)<1e-9
structure(S); print("STR04 check: OK")
