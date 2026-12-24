import sys, os, math, cmath
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import SVE06 as S
assert 100/4==25 and 3*25==75 and math.hypot(3,4)==5 and round(math.degrees(math.asin(.75)),1)==48.6 and round(100/math.sqrt(7),1)==37.8 and math.hypot(60,80)==100 and round(50/math.sin(math.pi/4),1)==70.7 and round(math.hypot(50,200))==206 and round(math.degrees(math.atan(.25)))==14
structure(S); print("SVE06 check: OK")
