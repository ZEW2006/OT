"""Independent finite searches. Python 3.10+ standard library. Never writes source files."""
from itertools import combinations_with_replacement as pairs, product
from collections import Counter
import json,math
def lab(limit,pathcap,depth,constant=False):
    # Immutable per-node tuple = (used partner slots, paths from x, paths from y, depth).
    # A NAND pair cannot be consumed twice because it always yields the same output.
    # Consequently only slot counts (not past partner names) affect future moves.
    start={12:(0,1,0,0),10:(0,0,1,0)}
    if constant: start[15]=(0,0,0,0)
    seen=set()
    best=[]
    def search(cur,hist):
        nonlocal best
        key=tuple(sorted(cur.items()))
        if key in seen:return False
        seen.add(key)
        if len(hist)>len(best):best=hist
        if len(cur)==16:return True
        avail=[x for x,t in sorted(cur.items(),key=lambda u:u[1][3]) if t[0]<limit and t[3]<depth]
        for a,b in pairs(avail,2):
            y=15^(a&b)
            if y in cur:continue
            path=[cur[a][j]+(cur[b][j] if a!=b else 0) for j in (1,2)]
            if max(path)>pathcap:continue
            d=1+max(cur[a][3],cur[b][3])
            new=cur.copy()
            for z in {a,b}: new[z]=(cur[z][0]+1,*cur[z][1:])
            new[y]=(0,*path,d)
            if search(new,hist+[[y,a,b,d,*path]]):return True
        return False
    success=search(start,[])
    return dict(partners=limit,paths=pathcap,depth=depth,free_true=constant,states=len(seen),
                coverage=len(best)+len(start),complete=success,example_y_a_b_d_px_py=best)
def graph3():
    depth={170:0,204:0,240:0}
    d=0
    while len(depth)<256:
        d+=1
        for a,b in pairs(list(depth),2):depth.setdefault(255^(a&b),d)
    parents=[[] for _ in range(256)]
    m=[set() for _ in range(256)]
    for a,b in pairs(range(256),2):
        t=255^(a&b)
        if depth[t]==1+max(depth[a],depth[b]):
            parents[t].append([a,b])
            m[a].add(b)
            m[b].add(a)
    z=Counter(v for row in parents if row for v in set.intersection(*map(set,row)))
    xyz=lambda v:(len(m[v]),len({255^(v&b) for b in m[v]}),z[v])
    assert m[45]==m[57] and 47 in m[45] and [255^(47&i) for i in (45,57)]==[210,214]
    assert m[10]&m[34]==m[42]
    eligible=[(v,w) for v,w in product(range(256),repeat=2) if v!=w and m[v] and m[v]<=m[w]]
    ok=[(v,w) for v,w in eligible if all(q&(v^w)==0 for q in m[v])]
    assert len(eligible)==562 and len(ok)==6
    assert len(set(xyz(i) for i in range(256)))==46
    def swap(a):
        return sum((a>>i&1)<<((i&4)+2*(i&1)+((i>>1)&1)) for i in range(8))
    assert swap(121)==121 and len(parents[121])==4
    assert all(sorted([swap(a),swap(b)])!=[a,b] for a,b in parents[121])
    return dict(xyz45=xyz(45),xyz57=xyz(57),targets=[210,214],intersection=len(m[42]),parent121=parents[121],
                cells=len(set(xyz(i) for i in range(256))),eligible=len(eligible),substitutes=ok)
if __name__=='__main__':
    out={'three':graph3(),'lab':[]}
    for args,n in [((1,1000,14),None),((16,1,14),12),((16,1,14,True),14),((2,2,14),14),((2,1000,5),None),((2,3,6),16),((3,1000,3),None),((3,2,4),16),((4,2,3),16)]:
        r=lab(*args)
        assert r['coverage']==n if n else r['coverage']<16
        out['lab'].append(r)
    print(json.dumps(out,indent=2))
