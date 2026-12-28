"""Readable 24-permutation certificates. 0..3 labels. Python standard library."""
import itertools as I, json
P=list(I.permutations(range(4)))
def rename(f,p):
    return sum(((f>>r)&1)<<sum(((r>>i)&1)<<p[i] for i in range(4)) for r in range(16))
def check(f,g,mode):
    qs={"forward":list(range(4)),"inverse":list(range(4,8)),"both":list(range(8))}[mode]
    Y={p:min(rename(65535^(f&rename(g,p)),u)for u in P) for p in P}
    def query(p,i): return p[i] if i<4 else p.index(i-4)
    def collision(B,qs):
        for p,u in I.combinations(B,2):
            if Y[p]!=Y[u] and all(query(p,q)==query(u,q)for q in qs):
                return [''.join(map(str,p)),Y[p],''.join(map(str,u)),Y[u]]
    def fixed(B,k):return [s for s in I.combinations(qs,k)if not collision(B,s)]
    common=next(t for k in range(4)if (t:=fixed(P,k)))
    depth=len(common[0])
    if depth==3:
        bad={str(q):collision(P,q)for q in I.combinations(qs,2)}
    else:bad={str(q):collision(P,q)for q in I.combinations(qs,depth-1)}
    assert all(bad.values())
    policies={}; blocked={}
    for a in qs:
        follow=[]
        for v in range(4):
            B=[p for p in P if query(p,a)==v]
            ok=[q for q in qs if q!=a and not collision(B,[q])]
            if not ok:
                blocked[a]=dict(answer=v,failures={q:collision(B,[q]) for q in qs if q!=a});break
            follow.append(ok[0])
        if len(follow)==4:policies[a]=follow
    return dict(f=f,g=g,queries=mode,blocked=blocked,alphabet=sorted(set(Y.values())),fixed=depth,sets=common,adaptive=2 if depth>1 and policies else depth,policies=policies,lower=bad)
if __name__=='__main__':
    print(json.dumps([check(f,g,mode)for f,g in [(8,584),(26,44),(44,26),(26,26),(44,582),(684,904)]for mode in ("forward","inverse","both")],indent=1))
