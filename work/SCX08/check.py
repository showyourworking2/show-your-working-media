import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
from common_checks import structure
from sympy import *
import SCX08 as S
R = Rational; z0 = lambda e: simplify(e) == 0
t = symbols("t", real=True); C = lambda e: expand(expand_complex(e))
g = cos(t)+I*sin(t); assert expand(diff(g, t)-I*g) == 0 and g.subs(t, 0) == 1 and z0(C(exp(I*t))-g)
assert z0(C(2*exp(I*pi/3))-(1+sqrt(3)*I)) and z0(C(4*exp(-I*pi/6))-(2*sqrt(3)-2*I))
z, w = 6*exp(2*pi*I/3), 2*exp(I*pi/6)
assert z0(C(z*w)-C(12*exp(5*pi*I/6))) and z0(C(z/w)-3*I) and z0(conjugate(C(z))-C(6*exp(-2*pi*I/3))) and 2*pi/3+pi/6 == 5*pi/6 and 2*pi/3-pi/6 == pi/2
assert expand((1+I)**8) == 16 and sqrt(2)**8 == 16 and z0(C(sqrt(2)*exp(I*pi/4))-1-I) and exp(2*pi*I) == 1 and exp(I*pi) == -1
assert exp(I*pi/2)+exp(I*pi) == I-1 and z0(C(-2*exp(I*pi/3))-C(2*exp(-2*pi*I/3)))
assert z0(C(exp(I*t)+exp(-I*t))-2*cos(t)) and expand(8*cos(t)**3 - expand_trig(2*cos(3*t)+6*cos(t))) == 0
assert z0(C(expand((exp(I*t)+exp(-I*t))**3) - (exp(3*I*t)+3*exp(I*t)+3*exp(-I*t)+exp(-3*I*t))))
structure(S); print("SCX08 check: OK")
