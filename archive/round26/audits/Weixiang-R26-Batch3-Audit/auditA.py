"""Independent certificate for the three-input, shallowest single-parent-table domain."""
from pathlib import Path
from itertools import combinations_with_replacement as pairs, product
from functools import lru_cache
from collections import defaultdict
import csv
root=Path("WX26/A/R26-A")
core=root/'phase3/core'
I=(170,204,240)
depth=dict.fromkeys(I,0)
def nand(a,b):return 255^(a&b)
while len(depth)<256:
    new={nand(a,b) for a,b in pairs(depth,2)}-depth.keys()
    assert new
    depth.update(dict.fromkeys(new,1+max(depth.values())))
opts=defaultdict(list)
for a,b in pairs(range(256),2):
    t=nand(a,b)
    if max(depth[a],depth[b])+1==depth[t]:opts[t].append((a,b))
assert sum(map(len,opts.values()))==3269
def read(path):
    with path.open(encoding="utf-8-sig",newline="") as src:return list(csv.DictReader(src))
def lift(op,x,y):
    return sum(((op>>(((x>>i)&1)+2*((y>>i)&1)))&1)<<i for i in range(8))
sensitive=[t for t in range(16) if all(any((t>>i^t>>(i^s))&1 for i in range(4)) for s in (1,2))]
groups=defaultdict(list)
for z in I:
    x,y=[w for w in I if w!=z]
    for F,G in product(sensitive,repeat=2):
        f=lift(F,x,y)
        groups[lift(G,f,z)].append((f,z,G))
assert len(groups)==114 and sum(map(len,groups.values()))==300
assert {(t,f) for t,g in groups.items() for f,_,_ in g}=={(int(x['H']),int(x['f']))for x in read(root/'cases.csv')}
# Every output has a bit mask of candidates. At a NAND, reachability takes union.
# For physical isolation, every leaf must stop at the cut or at the new input.
# Extending the DAG to a tree relaxes only consistency, hence gives upper bounds.
# Retain only maximal masks. Dominance is valid for the monotone union/intersection recurrences.
def scores(t,strict,table):
    g=groups[t]
    @lru_cache(None)
    def masks(v):
        if v in I:return (sum(1<<i for i,(_,z,_) in enumerate(g) if strict and z==v),)
        stop=sum(1<<i for i,(f,_,_) in enumerate(g) if f==v)
        states=set()
        for a,b in ([table[v]] if v in table else opts[v]):
            for x in masks(a):
                for y in (masks(b) if a!=b else (x,)):
                    states.add(stop|((x&y) if strict else (x|y)))
        return tuple(x for x in states if not any(y!=x and x&y==x for y in states))
    m=masks(t)
    mask=0
    for x in m:mask|=x
    return mask.bit_count(), max(x.bit_count() for x in m)
# The locations of the five disjoint obstructions are taken from the submitted proof.
hubs={127:(135,147,149),239:(30,154,156),251:(54,166,180),253:(86,198,210),254:(169,201,225)}
assert len(set(sum(hubs.values(),())))==15
for strict in (False,True):
    sc={t:scores(t,strict,{}) for t in groups}
    local=sum(x[0] for x in sc.values())
    per=sum(x[1] for x in sc.values())
    cap=per
    cover=sum(bool(x[1]) for x in sc.values())
    for v,ts in hubs.items():
        # A required shared node may use just one parent pair in the table.
        best=max(sum(scores(t,strict,{v:p})[1] for t in ts) for p in opts[v])
        cap-=sum(sc[t][1] for t in ts)-best
        cover-=max(0,sum(bool(sc[t][1]) for t in ts)-best)
    print('Strict' if strict else 'Reachable','upper',local,per,cap,cover)
    assert (local,per,cap,cover)==((138,98,88,72) if strict else (171,145,140,90))
def check(path):
    table={int(r['t']):tuple(sorted((int(r['a']),int(r['b'])))) for r in read(path) if int(r['t']) not in I}
    assert set(table)==set(opts) and all(p in opts[t] for t,p in table.items())
    @lru_cache(None)
    def leaves(t,cut):
        if t==cut or t in I:return {t}
        a,b=table[t]
        return leaves(a,cut)|leaves(b,cut)
    @lru_cache(None)
    def force(t,cut,bit):
        if t==cut:return 255*bit
        if t in I:return t
        return nand(*(force(u,cut,bit)for u in table[t]))
    row=[set()for _ in range(4)]
    for t,g in groups.items():
        for f,z,G in g:
            ends=leaves(t,f)
            a,b=force(t,f,0),force(t,f,1)
            flags=(f in ends,a!=b,(a,b)==(lift(G,0,z),lift(G,255,z)),ends=={f,z})
            assert all(int(x)>=int(y)for x,y in zip(flags,flags[1:]))
            for dest,keep in zip(row,flags):
                if keep:dest.add((t,f))
    ans=[len(x) for x in row]+[len({t for t,f in row[3]})]
    print(path.name,ans)
    return table,ans
old,v=check(root/'retain-table.csv')
assert v[:4]==[140,140,56,45]
_,v=check(core/'min_ret_preserve.csv')
assert v==[115,115,88,88,72]
check(core/'repair_only11.csv')
patch,v=check(core/'repair_all.csv')
assert v==[140,140,56,56,50] and sum(old[t]!=patch[t]for t in old)==9
# Compute complete response with two forced truth tables per request packed into a single integer.
# This second relaxation permits distinct choices for shared occurrences unless fixed at the hub.
def response(t,lock=None):
    g=groups[t]
    full=(1<<(16*len(g)))-1
    every=full//65535
    masks=[65535<<(16*i) for i in range(len(g))]
    rewrite={f:mask for (f,z,G),mask in zip(g,masks)}
    want=sum((lift(G,0,z)+256*lift(G,255,z))<<(16*i) for i,(f,z,G)in enumerate(g))
    @lru_cache(None)
    def calc(v):
        if v in I:return (v*257*every,)
        mark=rewrite.get(v,0)
        candidates=[lock[1]]if lock and lock[0]==v else opts[v]
        out=set()
        for a,b in candidates:
            for x in calc(a):
                for y in (calc(b) if a!=b else (x,)):
                    out.add(((full^(x&y))&~mark)|(mark&(65280*every)))
        return out
    hits={sum(1<<i for i,m in enumerate(masks) if (w^want)&m==0) for w in calc(t)}
    return sum(any(x&(1<<i) for x in hits) for i in range(len(g))),max(x.bit_count() for x in hits)
r={t:response(t)for t in groups}
individual=sum(s[0]for s in r.values())
shared=sum(s[1]for s in r.values())
maxval=shared
pairbound=sum(scores(t,False,{})[1] for t in groups)+shared
for v,ts in hubs.items():
    possible={(sum(scores(t,False,{v:p})[1] for t in ts),sum(response(t,(v,p))[1]for t in ts))for p in opts[v]}
    print('hub',v,'options',len(opts[v]),'bound pairs',sorted(possible))
    assert all(a<=5 and b<=1 and (a,b)!=(5,1)for a,b in possible)
    pairbound-=sum(scores(t,False,{})[1]+r[t][1]for t in ts)-max(a+b for a,b in possible)
    maxval-=sum(r[t][1]for t in ts)-1
assert pairbound==223
print('Reachable + Full response <=',pairbound)
print('Full response upper',individual,shared,maxval)
assert (individual,shared,maxval)==(138,98,88)
# Independent verification of the three-input symmetry obstruction.
def swap(v):
    return sum(((v>>((i&4)|((i&1)<<1)|((i&2)>>1)))&1)<<i for i in range(8))
assert sum(len(x)==1 for x in opts.values())==79
assert swap(121)==121 and len(opts[121])==4
for a,b in opts[121]:
    other=tuple(sorted((swap(a),swap(b))))
    assert other!=(a,b) and other in opts[121]
print('121 symmetry obstruction',opts[121])
print('PASS A')

