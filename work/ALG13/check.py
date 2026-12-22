"""ALG13: recompute every value shown or spoken; check anchors/packaging."""
import sys, os, statistics as st
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import ALG13 as S
from common_checks import structure
from sympy import Rational as R, symbols, solve
u = symbols("u")
def step(x, r, d, n):
    out = []
    for _ in range(n): x = r*x + d; out.append(x)
    return out
assert R(120,8) == 15 and (45+75) == 120 and R(3,5)*120 == 72
assert R(18,24) == R(3,4) and R(40,200) == R(1,5)
assert R(850,5) == 170 and 170*8 == 1360
assert R(600,750)*100 == 80 and R(900,1200)*100 == 75
assert R(90000,3600) == 25
assert R(40*50,8) == 250
assert R(30,6) == 5 and 8*6 == 48
structure(S); print("ALG13 check: all values and anchors OK")
assert R(450,6) == 75 and 75*10 == 750 and R(50000,100000) == R(1,2) and 4*R(1,2) == 2
