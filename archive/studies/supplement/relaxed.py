"""OT R26 supplemental, read-only. Rebuild the shortest-depth model and check 129 separate diagrams."""
import json,csv,itertools
from pathlib import Path
from functools import lru_cache
HERE=Path(__file__).resolve().parent
if not __debug__:raise SystemExit("Do not use -O")
I=(170,204,240)
N=lambda a,b:255^(a&b)
A=[[]for _ in range(256)]
for a,b in itertools.combinations_with_replacement(range(256),2):A[N(a,b)].append((a,b))
d={x:0 for x in I}
P={x:[] for x in I}
for k in range(1,6):
    for t in range(256):
        if t in d:continue
        pairs=[(a,b) for a,b in A[t] if max(d.get(a,100),d.get(b,100))==k-1]
        if pairs:P[t]=pairs;d[t]=k
assert len(d)==256 and sum(map(len,P.values()))==3269
def lift(v,a,b):
    return sum(((v>>(((a>>i)&1)+2*((b>>i)&1)))&1)<<i for i in range(8))
B=[v for v in range(16) if ((v^(v>>1))&5) and ((v^(v>>2))&3)]
cases=set()
for z in I:
    x,y=[t for t in I if t!=z]
    for u,v in itertools.product(B,repeat=2):
        f=lift(u,x,y)
        cases.add((f,lift(v,f,z)))
assert len(cases)==300
anc={}
for t in d:
    anc[t]={t}
    for a,b in P[t]:anc[t].update(anc[a],anc[b])
neg={(f,h) for f,h in cases if f not in anc[h]}
with (HERE.parent/'research/R26-A/cases.csv').open(encoding='utf-8-sig',newline='') as fp:
    assert neg=={(int(r['f']),int(r['H'])) for r in csv.DictReader(fp) if r['possible']=='0'}
def last_only(f,h):
    # Temporarily remove H. Generate every other point possible at its earliest depth.
    free=set(I);seen=set()
    for u in d:
        if u==h:continue
        for a,b in P[u]:
            if a in free and b in free:
                free.add(u)
                if u==f or a in seen or b in seen:
                    seen.add(u)
                    break
    e=min((1+max(d[a],d[b])for a,b in A[h] if a in free and b in free and (a in seen or b in seen)),default=None)
    if e is None:return False,False
    # Other points of depth <= e cannot use H. Later ones may reuse it.
    return True,all(t==h or d[t]>e or t in free for t in d)
def optimistic(f,h):
    # Relax consistency on all other branches to upper-bound reachability by depth d(H).
    s={f}
    for k in range(d[f]+1,d[h]+1):
        nxt={N(a,b) for a in s for b in d if d[b]<k}
        s|=nxt
    return h in s
def verify(f,h,rows):
    G={t:(a,b) for t,a,b in rows}
    assert len(G)==len(rows) and not set(G).intersection(I)
    seen=set()
    @lru_cache(None)
    def value(t):
        if t in I:return t,t,0
        assert t not in seen and t in G
        seen.add(t)
        a,b=G[t]
        assert N(a,b)==t
        x0,x1,dx=value(a)
        y0,y1,dy=value(b)
        # Force f to 0 and 1, then check restoring f gives H on all eight rows.
        u,v=(0,255) if t==f else (N(x0,y0),N(x1,y1))
        assert ((u&(255^f))|(v&f))==t
        return u,v,1+max(dx,dy)
    u,v,e=value(h)
    assert u!=v and e>=d[h] and seen==set(G)
    return e
data=json.loads((HERE/'relaxed129.json').read_bytes())
assert len(data)==len(neg)==129 and {(r['f'],r['H']) for r in data}==neg
single=full=keep=0
for r in data:
    f,h=r['f'],r['H']
    x,y=last_only(f,h)
    single+=x;full+=y
    exact=verify(f,h,r['gates'])==d[h]
    assert exact==optimistic(f,h)
    keep+=exact
assert (single,full,keep)==(81,60,12)
print('PASS 300 chains, 171 shortest, 129 excluded; only H delayed:',single,'local /',full,'full table')
print('PASS 129 separate functional witnesses, including exactly',keep,'with H at minimal depth.')
