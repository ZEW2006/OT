"""Independent cross-check on NAND graphs. No external packages required."""
from itertools import combinations_with_replacement
from math import comb
import json
def count(n):
    full=(1<<(1<<n))-1
    xx=[sum(1<<i for i in range(1<<n) if i>>j & 1) for j in range(n)]
    depth={x:0 for x in xx}
    ps={}
    for d in range(1,4):
        for x,y in combinations_with_replacement(tuple(depth),2):
            t=full^(x&y)
            if depth.setdefault(t,d)==d:ps.setdefault(t,[]).append((x,y))
    old=lambda t: all((t & ((1<<8)-1))==(t>>(j*8) & 255) for j in range(1,1<<(n-3)))
    last=lambda t: (t>> (1<<(n-1)))!=(t&((1<<(1<<(n-1)))-1))
    old2={t for t in depth if depth[t]<3 and old(t)}
    M=sum(not old(t) and all(x in old2 or y in old2 for x,y in ps[t]) for t in ps)
    anchor=full^(xx[0]&xx[1])
    a={t:len(v) for t,v in ps.items() if last(t) and all(anchor in pair for pair in v)}
    h=n-3
    k=n-3
    return dict(n=n,total=len(depth),old_required=M,predicted=483*k+622*comb(k,2)+369*comb(k,3)+81*comb(k,4),
                anchor=len(a),fixed=sum(r==1 for r in a.values()),predicted_anchor=13+23*h+15*comb(h,2)+3*comb(h,3))
if __name__=='__main__':
    out=[count(n) for n in range(3,8)]
    print(json.dumps(out,indent=1))
    for v in out:
        assert v['old_required']==v['predicted']
        assert v['anchor']==v['predicted_anchor'] and v['fixed']==v['anchor']-(v['n']-3)
