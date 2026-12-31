def cpm(A):
    es={}
    def EF(a): return ES(a)+A[a][0]
    def ES(a): return max((EF(p) for p in A[a][1]),default=0)
    T=max(EF(a) for a in A)
    def LS(a): return min((LS(s) for s in A if a in A[s][1]),default=T)-A[a][0]
    return T,{a:ES(a) for a in A},{a:LS(a) for a in A}
def proj(**d):
    A={'A':(3,''),'B':(6,''),'C':(2,'A'),'D':(4,'A'),'E':(3,'BC'),'F':(6,'D'),'G':(2,'EF')}
    for k,v in d.items(): A[k]=(v,A[k][1])
    return cpm(A)
T,es,ls=proj()
assert T==15 and es==dict(A=0,B=0,C=3,D=3,E=6,F=7,G=13) and ls==dict(A=0,B=4,C=8,D=3,E=10,F=7,G=13)
assert proj(B=9)[0]==15 and proj(D=6)[0]==17 and proj(F=4)[0]==13; assert 3+6+2+4+3+6+2==26
X={'P':(4,''),'Q':(3,''),'R':(5,'P'),'S':(6,'Q'),'T':(2,'RS'),'U':(4,'S')}
T,es,ls=cpm(X); assert T==13 and (es['R'],es['S'],es['T'],es['U'])==(4,3,9,9) and ls['R']-es['R']==2
assert [a for a in X if ls[a]==es[a]]==['Q','S','U']; X['R']=(8,'P'); assert cpm(X)[0]==14
print("NET08 check: OK")
