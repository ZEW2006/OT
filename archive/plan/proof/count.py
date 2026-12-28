"""Count labelled tables by sparse integer sum-product elimination.

Each original factor gives weight 1 to allowed tuples and omits the others.
For a position t, multiply every factor containing t on agreeing keys, then
sum the weights over t. Distributivity makes this equivalent to a full sum
over all assignments. Disconnected factors contribute multiplicatively.
"""
from pathlib import Path
from itertools import product
from collections import defaultdict
from math import prod
from operator import itemgetter
import json
# Adapted from the project's R22 qa/count_rules.py. This copy reads the exported
# forbidden patterns directly. It never modifies the source directory.
import csv
base=Path(__file__).resolve().parent
allowed=json.loads((base/'allowed.json').read_bytes())
sizes={int(k):len(v) for k,v in allowed.items()}
assert len(sizes)==253 and sum(sizes.values())==604
rules=defaultdict(set)
with (base/'forbidden.csv').open(encoding='utf-8-sig')as f:
    for row in csv.DictReader(f):
        r=[]
        for i in range(1,int(row['arity'])+1):
            t=row['t'+str(i)]
            j=allowed[t].index([int(row['a'+str(i)]),int(row['b'+str(i)])])
            r.append((int(t),j))
        scope,vals=zip(*sorted(r))
        rules[scope].add(vals)
assert [sum(len(v)for s,v in rules.items()if len(s)==k)for k in (2,3)]==[1713,159]
cartesian=prod(sizes.values())
assert sum(map(len,rules.values()))==1872
def join(A,B):
    x,a=A
    y,b=B
    common=tuple(v for v in x if v in y)
    tail=tuple(v for v in y if v not in common)
    g=itemgetter(*(x.index(i) for i in common))
    h=itemgetter(*(y.index(i) for i in common))
    if not tail:
        idx=[x.index(i) for i in y]
        return (x,{t:val*w for t,val in a.items() if (w:=b.get(tuple(t[i] for i in idx),0))})
    index=defaultdict(list)
    idx=[y.index(i) for i in tail]
    for t,w in b.items():
        index[h(t)].append((tuple(t[i] for i in idx),w))
    return (x+tail,{t+p:val*w for t,val in a.items() for p,w in index.get(g(t),())})
def count():
    factors=[]
    for scope,bad in rules.items():
        rows=product(*(range(sizes[t]) for t in scope))
        factors.append((scope,{r:1 for r in rows if r not in bad}))
    pending=set(sizes)
    result=1
    steps=[]
    while pending:
        graph={t:set()for t in pending}
        for s,_ in factors:
            for t in s:graph[t].update(s)
        for t in graph:graph[t].discard(t)
        def cost(t):
            out=graph[t]
            return (sum(sizes[i]*sizes[j] for i in out for j in out if i<j and i not in graph[j]),
                    prod(sizes[i] for i in out),t)
        t=min(pending,key=cost)
        pending.remove(t)
        bucket=[f for f in factors if t in f[0]]
        factors=[f for f in factors if t not in f[0]]
        if not bucket:
            result*=sizes[t]
            continue
        s,a=min(bucket,key=lambda f:len(f[1]))
        bucket.remove((s,a))
        while bucket:
            def estimate(f):
                z,b=f
                # Scale every ordering score by the same integer to avoid division loss.
                scale=cartesian//prod(sizes[j] for j in z if j in s)
                return (len(b)*scale,len(b))
            item=min(bucket,key=estimate)
            bucket.remove(item)
            s,a=join((s,a),item)
        ix=s.index(t)
        out=defaultdict(int)
        for row,w in a.items():
            out[row[:ix]+row[ix+1:]]+=w
        steps.append((t,len(a),len(out)))
        if len(a)>10000: print(steps[-1],flush=True)
        if len(s)==1:result*=out[()]
        else:factors.append((s[:ix]+s[ix+1:],out))
    assert not factors
    return result,steps
if __name__=='__main__':
    total,steps=count()
    print(total)
    used={j for scope in rules for j in scope}
    free={j:sizes[j] for j in sizes if j not in used and sizes[j]>1}
    multiplier=prod(free.values())
    assert total%multiplier==0
    assert total==12435566174516456471248733705601024
    def rename(v,p):
        return sum(((v>>i)&1)<<sum(((i>>k)&1)<<p[k] for k in range(3)) for i in range(8))
    for p in product(range(3),repeat=3):
        if len(set(p))!=3 or p==(0,1,2):continue
        mapping=[rename(i,p)for i in range(256)]
        obstruct=[]
        for u,opt in allowed.items():
            t=int(u)
            image=[sorted([mapping[a],mapping[b]]) for a,b in opt]
            assert sorted(image)==sorted(allowed[str(mapping[t])])
            if t==mapping[t]and not any(x==y for x,y in zip(image,opt)):obstruct.append(t)
        assert obstruct
        print('obstruction',p,min(obstruct))
    assert total%6==0
    print('orbits under renaming (cost invariance)',total//6)
