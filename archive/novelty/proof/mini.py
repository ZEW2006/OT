"""Small certificates for P01 and P02, plus the equivariance obstruction. Python 3.
These checks do not reprove global bounds."""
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
def cost(T):
    @functools.lru_cache(None)
    def anc(u):
        if u in proj:return set()
        a,b=T[u]
        return {a,b}|anc(a)|anc(b)
    return sum(len(anc(u)) for u in T),sum(len(set(v)) for v in T.values())
T0=table('base.csv')
tri={79:[(179,240),(187,240)],115:[(175,204),(143,204)],188:[(115,207),(79,115)]}
goods=[];bads=[]
for bits in it.product([0,1],repeat=3):
    T=T0.copy();T.update({u:tri[u][b]for u,b in zip(tri,bits)})
    c=cost(T);print('P01',bits,c)
    assert c==(1856+bits[2]*(bits[0]^bits[1]),435)
    (goods if c[0]==1856 else bads).append(T)
for T in bads:
    for u,v in it.combinations_with_replacement(P,2):
        assert any(X[u]==T[u] and X[v]==T[v]for X in goods)
print('P01: both bad tables pass all 32131 projections')
def swapxy(u):return sum(((u>>((r&4)|((r&1)<<1)|((r&2)>>1)))&1)<<r for r in range(8))
assert swapxy(121)==121 and depth[121]==4 and len(P[121])==4
for a,b in P[121]:assert sorted((swapxy(a),swapxy(b)))!=[a,b]
print('P03: 121',sorted(P[121]))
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
    return sums
for file,score in [('structure.csv',[140,140,56,45]),('response.csv',[115,115,88,88])]:
    vals=check(table(file));print(file, vals);assert vals==score
print('PASS')
