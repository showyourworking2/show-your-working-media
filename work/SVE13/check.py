import sys, os, math, cmath
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import SVE13 as S
ux,uy=20*math.cos(math.pi/6),20*math.sin(math.pi/6)
assert math.isclose(ux,10*3**.5) and math.isclose(uy,10)
assert 10*2-5*4==0 and 10-5==5 and round(20*3**.5,1)==34.6
x=ux*0.7; assert math.isclose(x/3**.5-x*x/60, 10*.7-5*.49)
assert 15+10*3-5*9==0 and 8*3==24 and 9-6-3==0
structure(S); print("SVE13 check: OK")
