from sympy import Rational as R
assert R(30,600)==R('0.05'); assert R(360,600)*50==30 and R(240,600)*50==20; assert R(9,20)==R('0.45')
assert R(350,500)*40==28 and R(150,500)*40==12; assert 360+240==600 and 350+150==500
print("PRB15 check: OK")
