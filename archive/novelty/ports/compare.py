from pathlib import Path
from collections import Counter
import sys
P=Path(__file__).resolve().parent
def parse(f):
    rows=Counter()
    for line in Path(f).read_text('utf-8-sig').splitlines():
        if line.startswith("n="):
            n=int(line[2]);continue
        if not line.strip():continue
        seq=line.split()
        if ','in seq[-1]:seq=[str(n)]+seq[:-1]
        *key,total=map(int,seq)
        assert len(key)==7
        rows[tuple(key)]+=total
    return rows
a=parse(P/'direct-cs.txt');b=parse(P/'direct-np.txt')
assert a==b
for path in sys.argv[1:]:assert parse(path)==a
assert sum(a.values())==16+144+6400+15872256
assert all(a[n,u,v,p,q,r,s]==a[n,p,q,u,v,r,s]for n,u,v,p,q,r,s in a)
for n in range(1,5):
    only=both=needjoint=lost=fixedmix=0
    for (k,u,v,p,q,r,s),z in a.items():
        if k!=n:continue
        only+=z*(u>v)
        both+=z*(r>s)
        needjoint+=z*(min(v,q,r)>s)
        lost+=z*(u>v and r==s)
        fixedmix+=z*(min(v,q)>r)
    expected=(136768,239776,188448,111104,4096) if n==4 else (0,0,0,0,0)
    assert (only,both,needjoint,lost,fixedmix)==expected
    print(n,only,both,needjoint,lost,fixedmix)
print("PASS: all nonempty bins agree")
