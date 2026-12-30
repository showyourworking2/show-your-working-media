import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
import SFG02 as SPEC
from sympy import *
x = symbols("x")
eq = lambda a, b: simplify(a - b) == 0
f=1/(x**2-4); assert solve(x**2-4)==[-2,2] and f.subs(x,0)==Rational(-1,4) and diff(f,x).subs(x,0)==0 and diff(f,x,2).subs(x,0)<0
assert f.subs(x,1)<0 and f.subs(x,3)>0 and limit(f,x,oo)==0
g=(2*x+1)/(x-1); assert eq(g,2+3/(x-1)) and limit(g,x,oo)==2 and g.subs(x,0)==-1 and g.subs(x,Rational(-1,2))==0
h=(x**2-2*x+2)/(x-1); assert eq(h,x-1+1/(x-1)) and expand((x-1)**2+1)==x**2-2*x+2 and h.subs(x,0)==-2 and h.subs(x,2)==2
assert (h-(x-1)).subs(x,5)>0 and (h-(x-1)).subs(x,-5)<0
k=(x-2)/(x**2-4); assert eq(k,1/(x+2)) and limit(k,x,2)==Rational(1,4)
m=x/(x**2+1); assert m.subs(x,0)==0 and limit(m,x,oo)==0
q=(2*x**2-8)/(x**2-1); assert limit(q,x,oo)==2 and set(solve(2*x**2-8))=={-2,2} and q.subs(x,0)==8 and eq(q,2-6/(x**2-1))
assert diff(q,x).subs(x,0)==0 and diff(q,x,2).subs(x,0)>0 and q.subs(x,10)<2 and diff(q,x).subs(x,3)>0
structure(SPEC); print("SFG02 check: OK")
