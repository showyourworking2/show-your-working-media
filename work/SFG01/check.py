import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import SFG01 as SPEC
from sympy import *
x = symbols("x")
eq = lambda a, b: simplify(a - b) == 0
f1 = (5*x-1)/(x**2-x-2); assert eq(f1, 3/(x-2)+2/(x+1)); assert expand(3*(x+1)+2*(x-2)) == 5*x-1
assert (5*x-1).subs(x,2)==9 and (5*x-1).subs(x,-1)==-6 and factor(x**2-x-2)==(x-2)*(x+1)
f2 = (3*x**2+3*x+3); assert eq(f2/((x-1)*(x+2)**2), 1/(x-1)+2/(x+2)-3/(x+2)**2)
assert f2.subs(x,1)==9 and f2.subs(x,-2)==9
f3 = 3*x**2+2*x-1; assert eq(f3/((x-1)*(x**2+1)), 2/(x-1)+(x+3)/(x**2+1)); assert f3.subs(x,1)==4
A,B,C=symbols("A B C"); p=Poly(expand(A*(x**2+1)+(B*x+C)*(x-1)),x); assert p.coeff_monomial(x**2)==A+B and p.coeff_monomial(1)==A-C
p=Poly(expand(A*(x+2)**2+B*(x-1)*(x+2)+C*(x-1)),x); assert p.coeff_monomial(x**2)==A+B
assert eq((x**2+1)/(x**2-1), 1+2/(x**2-1))
g=(x+7)/(x**2-x-2); assert eq(g, 3/(x-2)-2/(x+1)) and (x+7).subs(x,-1)==6
F=3*log(x-2)-2*log(x+1); assert eq(diff(F,x),g)
v=F.subs(x,4)-F.subs(x,3); assert abs(N(v-log(Rational(128,25))))<1e-12; assert abs(N(Integral(g,(x,3,4)))-N(log(Rational(128,25))))<1e-9
structure(SPEC); print("SFG01 check: OK")
