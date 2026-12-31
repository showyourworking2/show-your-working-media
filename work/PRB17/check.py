from sympy import Rational as R, sqrt, N, erf, ceiling
Phi=lambda z:(1+erf(z/sqrt(2)))/2
for z,c in [(1.645,0.90),(1.96,0.95),(2.576,0.99)]: assert abs(float(N(2*Phi(z)-1))-c)<2e-4
E_=lambda p,n,z:float(z*sqrt(p*(1-p)/n))
e=E_(R(120,200),200,R('1.96')); assert round(e,3)==0.068 and (round(0.6-e,3),round(0.6+e,3))==(0.532,0.668)
assert round(float(sqrt(R('0.24')/200)),5)==0.03464
f=E_(R('0.6'),200,R('2.576')); assert round(f,3)==0.089 and (round(0.6-f,3),round(0.6+f,3))==(0.511,0.689)
n=(R('1.96')/R('0.03'))**2/4; assert round(float(n),1)==1067.1 and ceiling(n)==1068
assert E_(R('0.5'),1067,R('1.96'))>0.03>=E_(R('0.5'),1068,R('1.96'))
g=E_(R('0.52'),400,R('1.96')); assert round(g,3)==0.049 and (round(0.52-g,3),round(0.52+g,3))==(0.471,0.569)
m=(R('1.96')/R('0.02'))**2*R('0.52')*R('0.48'); assert 2350<float(m)<2450
assert (R('0.24')+R('0.36'))/2==R('0.3') and (R('0.36')-R('0.24'))/2==R('0.06')
assert round(float(R('0.21')*(R('1.96')/R('0.06'))**2))==224
print("PRB17 check: OK")
