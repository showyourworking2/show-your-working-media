from sympy import Rational as R
assert 5000/R('0.04')==125000; assert R('0.045')/12==R('0.00375') and 200000*R('0.00375')==750
assert R('0.06')/4==R('0.015') and 1200/R('0.015')==80000; assert R(2500,250000)*4==R('0.04')
assert 200000*R('0.045')==9000; assert 800>750
assert R('0.054')/12==R('0.0045') and 480000*R('0.0045')==2160
a=2500/R('0.0045'); assert round(float(a),2)==555555.56 and round(float(a)-480000,2)==75555.56
print("FIN15 check: OK")
