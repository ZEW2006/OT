"""OT-03. Rebuild the legal domain, verify both tables and evaluate all 300 requests."""
import csv,itertools as it,functools
from pathlib import Path
from collections import Counter
root=Path(__file__).resolve().parent
proj=[170,204,240];depth=dict.fromkeys(proj,0)
for k in range(1,7):
    for a,b in it.combinations_with_replacement(list(depth),2):depth.setdefault(255^(a&b),k)
assert len(depth)==256
def parents(u):
    return [(a,b)for a,b in it.combinations_with_replacement(range(256),2)
            if max(depth[a],depth[b])+1==depth[u] and 255^(a&b)==u]
P={u:set(parents(u))for u in depth if depth[u]}
assert sum(map(len,P.values()))==3269
def table(name):
    with (root/name).open(encoding='utf-8-sig') as f:
        T={int(row['t']):(int(row['a']),int(row['b'])) for row in csv.DictReader(f)}
    assert T.keys()==P.keys() and all(v in P[u]for u,v in T.items())
    return T
def binary(t,a,b):return sum(((t>>(((a>>r)&1)+2*((b>>r)&1)))&1)<<r for r in range(8))
def check(T):
    counts=Counter(); sums=[0]*4;chs=set()
    for x,y,z in [(204,240,170),(170,240,204),(170,204,240)]:
        for f,g in it.product([1,2,4,6,7,8,9,11,13,14],repeat=2):
            u=binary(f,x,y);target=binary(g,u,z);chs.add((u,target))
            @functools.lru_cache(None)
            def cut(v):
                if v==u:return 0,255,{u}
                if v in proj:return v,v,{v}
                a,b=map(cut,T[v]);return 255^(a[0]&b[0]),255^(a[1]&b[1]),a[2]|b[2]
            p,q,leaves=cut(target)
            L1=u in leaves
            L2=L1 and p!=q
            L3=L2 and (p,q)==(binary(g,0,z),binary(g,255,z))
            L4=L3 and leaves=={u,z}
            # Equality of the two Boolean differences is equivalent to full response
            # only because the uncut output is already known correct.
            assert L3==((p^q)==(binary(g,0,z)^binary(g,255,z)))
            for k,hit in enumerate([L1,L2,L3,L4]):sums[k]+=int(hit)
    assert len(chs)==300 and len(set(v for u,v in chs))==114
    assert (T[20],T[235],T[255])==((235,255),(60,85),(15,240)) if sums[0]==140 else True
    return sums
for file,score in [('structure.csv',[140,140,56,45]),('response.csv',[115,115,88,88])]:
    vals=check(table(file));print(file, vals);assert vals==score
print('PASS')
