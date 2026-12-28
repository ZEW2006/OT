"""Rebuild P02 upper bounds. All operations are over 8-row truth tables."""
import csv,itertools as it
from collections import defaultdict
from functools import lru_cache
from mini import P, binary,proj,root
groups=defaultdict(list)
for z in proj:
    x,y=(u for u in proj if u!=z)
    for f,g in it.product([1,2,4,6,7,8,9,11,13,14],repeat=2):
        u=binary(f,x,y);v=binary(g,u,z)
        groups[v].append((u,binary(g,255^u,z)))
def bounds(v,targets,hub=None,pair=None):
    # Reachable ancestor sets and responses to flipping f. Each 8-bit block
    # stores one intervention. Merging independently chosen child states
    # permits inconsistent upstream definitions, so the bound is safe.
    n=len(targets);ones=(1<<(8*n))-1
    ids={u:i for i,(u,t) in enumerate(targets)};mul=ones//255
    @lru_cache(None)
    def at(w):
        if w in proj:return {0},{w*mul}
        pos=ids.get(w);marker=0 if pos is None else 1<<pos
        override=0 if pos is None else (255<<8*pos)
        hit=set();resp=set()
        for a,b in ([pair]if w==hub else P[w]):
            ha,ra=at(a);hb,rb=at(b)
            if a==b:
                hit.update(i|marker for i in ha)
                resp.update(((ones^i)&~override)|(((255-w)*mul)&override)for i in ra)
            else:
                hit.update(i|j|marker for i in ha for j in hb)
                resp.update(((ones^(i&j))&~override)|(((255-w)*mul)&override)for i in ra for j in rb)
        return hit,resp
    h,r=at(v)
    return max(c.bit_count()for c in h),max(sum(((c>>(8*i))&255)==expect for i,(_,expect)in enumerate(targets))for c in r)
per={v:bounds(v,ts)for v,ts in groups.items()}
caps=[sum(x[i]for x in per.values())for i in (0,1)]
assert caps==[145,98],caps
score=sum(caps)
triples={127:[135,147,149],239:[30,154,156],251:[54,166,180],253:[86,198,210],254:[169,201,225]}
assert len(set(sum(triples.values(),[])))==15
with (root/'cuts.csv').open(encoding='utf-8-sig')as f:
    rows={(int(r['k']),int(r['a']),int(r['b'])):(int(r['struct']),int(r['response'])) for r in csv.DictReader(f)}
for k,hs in triples.items():
    prev=[sum(per[v][i]for v in hs)for i in (0,1)];scores=[]
    for a,b in P[k]:
        s=[bounds(v,[t],k,(a,b)) for v in hs for t in groups[v]]
        now=tuple(map(sum,zip(*s)));assert now==rows[k,a,b],(k,a,b,now)
        scores.append(now)
    after=list(map(max,zip(*scores)));both=max(map(sum,scores))
    print(k,len(scores),prev,after,both)
    for i in (0,1):caps[i]+=after[i]-prev[i]
    score+=both-sum(prev)
print("upper",caps,"combined <=",score)
assert (caps,score)==([140,88],223)