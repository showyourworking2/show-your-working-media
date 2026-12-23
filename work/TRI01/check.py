"""TRI01: recompute every value shown or spoken; check anchors/packaging."""
import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import TRI01 as S
from common_checks import structure
from sympy import Rational as R, tan, pi, atan, N
d = lambda a: a*pi/180
assert round(float(N(20*tan(d(35)))),1) == 14.0 and R(3,4) == R(75,100)
th = float(N(atan(R(3,4))*180/pi)); assert round(th,2) == 36.87 and int(th) == 36 and round((th-36)*60) == 52
assert round(float(N(45/tan(d(18)))),1) == 138.5
d1, d2 = N(60/tan(d(25))), N(60/tan(d(40)))
assert round(float(d1),1) == 128.7 and round(float(d2),1) == 71.5 and round(float(d1-d2),1) == 57.2
structure(S); print("TRI01 check: all values and anchors OK")
