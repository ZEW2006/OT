"""Direct 24-permutation checks, independent of bitset counting (Python 3.10+)."""
from itertools import permutations,combinations
from pathlib import Path
P=list(permutations(range(4)))
Q={p:p+tuple(p.index(i) for i in range(4)) for p in P}
def supp(v):return {frozenset(i for i in range(4) if r>>i&1) for r in range(16) if v>>r&1}
def permute(S,p):return {frozenset(p[i] for i in s) for s in S}
def canon(Z):
    return 65535-max(sum(1<<sum(1<<i for i in row) for row in permute(Z,p)) for p in P)
Y={p:canon(supp(44)&permute(supp(582),p)) for p in P}
d={}
for p in P:
    r=p.index(1);s=p[3-r]
    assert d.setdefault((r,s),Y[p])==Y[p]
T=[[d[r,s] for s in (0,2,3)] for r in range(4)]
assert T==[[61183,65279,61435]]*2+[[61439,65535,61439]]*2
print('Table 1',T)
def ok(q,v,q1):
    block=[p for p in P if Q[p][q]==v]
    assert len(block)==6 and len({Y[p] for p in block})>1
    return all(Q[p][q1]!=Q[u][q1] or Y[p]==Y[u] for p,u in combinations(block,2))
L=[[''.join(str(j) for j in range(8) if ok(i,v,j)) or '-' for v in range(4)] for i in range(8)]
assert L==[['-','3','-','-'],['-','2','-','-'],['-','16','-','-'],['-','06','-','-'],['-']*4,['3','2','16','06'],['-']*4,['-']*4]
print('Table 2, 0123=forward,4567=inverse',L)
rows=[list(map(int,x.split())) for x in (Path(__file__).parent/'expected.txt').read_text(encoding='utf-8-sig').splitlines() if x]
def stats(n):
    R=[r for r in rows if r[0]==n]
    return (sum(r[-1] for r in R), sum(r[-1] for r in R if r[6]<r[5]),sum(r[-1] for r in R if r[2]==r[4]==r[5]==3 and r[6]==2))
assert [stats(i) for i in range(1,5)]==[(16,0,0),(144,0,0),(6400,0,0),(15872256,239776,188448)]
assert sum(r[-1] for r in rows if r[0]==4 and r[2]<r[1])==136768
print('Table 3 totals checked. Run directions.py to regenerate expected.txt.')
