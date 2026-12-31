from sympy import Rational as R, sqrt, binomial, erf, N
Phi=lambda z:(1+erf(z/sqrt(2)))/2
assert [binomial(3,x)*R(1,8) for x in range(4)]==[R(1,8),R(3,8),R(3,8),R(1,8)]
assert sum(R(x,3)*binomial(3,x)/8 for x in range(4))==R(1,2)
sd=lambda p,n:sqrt(p*(1-p)/n)
assert sd(R(1,5),100)==R(1,25); assert 100*R(1,5)==20 and 100*R(4,5)==80
assert (R('0.26')-R('0.2'))/R('0.04')==R(3,2); assert round(float(N(1-Phi(1.5))),4)==0.0668
assert sd(R(1,2),100)==R(1,20); assert (R('0.6')-R('0.5'))*20==2; assert round(float(N(1-Phi(2))),3)==0.023
assert sd(R('0.36'),144)==R('0.04'); assert (R('0.3')-R('0.36'))/R('0.04')==R(-3,2)
assert R('0.36')*R('0.64')==R('0.2304'); assert R('0.2304')/R('0.0004')==576
print("PRB16 check: OK")
