from itertools import combinations
def mst(W, drop=()):
    V={x for e in W for x in e[:2]}; best=None
    E=[e for e in W if e[:2] not in drop]
    for c in combinations(E,len(V)-1):
        p={v:v for v in V}
        def f(x):
            while p[x]!=x: x=p[x]
            return x
        ok=True
        for a,b,w in c:
            if f(a)==f(b): ok=False; break
            p[f(a)]=f(b)
        if ok: best=min(best or 1e9,sum(w for *_,w in c))
    return best
import ast,re
src=open('specs/NET07.py').read()
g=lambda n: ast.literal_eval(re.search(rf"^{n} = (\[.*\])$",src,re.M).group(1))
assert mst(g('W'))==11 and len(g('W'))==7; assert mst(g('W2'))==22; assert mst(g('W3'))==18; assert mst(g('W3'),[("B","C")])==20
print("NET07 check: OK")
