import sys, os, math
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import SCA13 as S
R = Rational
x, y, r, h, t = symbols("x y r h t", positive=True)
k = math.log(1.6)/2; assert round(k, 3) == .235 and round(math.log(8)/k, 1) == 8.8
P = 1000/(1+9*exp(-t/2)); assert simplify(diff(P, t)-P/2*(1-P/1000)) == 0 and P.subs(t, 0) == 100 and limit(P, t, oo) == 1000 and simplify(P/(1000-P)-exp(t/2)/9) == 0
assert simplify(1000/(x*(1000-x))-1/x-1/(1000-x)) == 0 and solve(diff(x/2*(1-x/1000), x)) == [500]
Q = 20*(1-exp(-t/20)); assert simplify(diff(Q, t)-1+Q/20) == 0 and Q.subs(t, 0) == 0 and round(20*(1-math.exp(-1)), 1) == 12.6
assert R(50, 70)*50 == R(250, 7) and round(250/7, 1) == 35.7 and round(S.COF(10), 1) == 55.7 and abs(S.COF(5)-70) < 1e-9 and S.COF(0) == 90
q = 4*exp(-t/25); assert simplify(diff(q, t)+2*q/50) == 0 and round(25*math.log(4), 1) == 34.7
structure(S); print("SCA13 check: OK")
