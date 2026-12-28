"""Check all individual and per-output lower witnesses against computed upper bounds."""
from upper import *
import json
def evaluate(T,h,u,z,g):
    def go(v):
        if v==u:return 0,255,{u}
        if v in proj:return v,v,{v}
        a,b=map(go,T[v])
        return 255^(a[0]&b[0]),255^(a[1]&b[1]),a[2]|b[2]
    p,q,L=go(h)
    a=u in L
    b=a and p!=q
    c=b and (p,q)==(binary(g,0,z),binary(g,255,z))
    return [a,b,c,c and L=={u,z}]
idx=defaultdict(list)
for z in proj:
    x,y=[x for x in proj if x!=z]
    for f,g in it.product([1,2,4,6,7,8,9,11,13,14],repeat=2):
        u=binary(f,x,y);idx[binary(g,u,z)].append((u,z,g))
proofs=json.loads((root/'proofs.json').read_text(encoding='utf-8-sig'))
assert len(proofs)==len(idx)==len({p['H'] for p in proofs})==114
top=[0,0];num=[0,0]
for p in proofs:
    h=p['H']
    high=[set(),set()]
    for j,(u,t) in enumerate(groups[h]):
        assert idx[h][j][0]==u
        m=bounds(h,[(u,t)])
        for i in (0,1):
            if m[i]:high[i].add(j)
    for i in (0,1):
        union=set();best=0
        for w in p['levels'][2*i+1]['witnesses']:
            table={v:(a,b) for v,a,b in w['pairs']}
            assert len(table)==len(w['pairs']) and all(tuple(sorted(ab)) in P[v] for v,ab in table.items())
            hits={j for j,(u,z,g) in enumerate(idx[h]) if evaluate(table,h,u,z,g)[2*i+1]}
            union|=hits;best=max(best,len(hits))
        assert high[i]==union and best==per[h][i],(h,i,high[i],union,best,per[h][i])
        top[i]+=best;num[i]+=len(union)
assert num==[171,138] and top==[145,98]
print('Verified individual and per-output maxima',num,top)
