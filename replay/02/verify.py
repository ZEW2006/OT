"""OT 02. Closed forms, truth tables and outer arrival levels. Standard library."""
from pathlib import Path
import csv,itertools as it
from collections import Counter
assert __debug__
def layers(n,seed=None,depth=10):
    width=1<<n; mask=(1<<width)-1
    if seed is None:seed=[sum(1<<i for i in range(width) if i>>j&1) for j in range(n)]
    d=dict.fromkeys(seed,0)
    for k in range(1,depth+1):
        pairs=it.combinations_with_replacement(list(d),2)
        for a,b in pairs:d.setdefault(mask^(a&b),k)
        if len(d)==mask+1:break
    return d
d={n:layers(n) for n in [1,2,3]};D=layers(4,depth=4)
# Finish four inputs by union-convolution over zero sets, avoiding 50M pairs.
def zeta(a,sgn):
    for b in range(16):
        for i in range(65536):
            if i&(1<<b):a[i]+=sgn*a[i^(1<<b)]
for j in (5,6):
    a=[int((65535^i) in D) for i in range(65536)]
    zeta(a,1);a=[i*i for i in a];zeta(a,-1)
    assert min(a)>=0 and sum(a)==len(D)**2
    for i,v in enumerate(a):
        if v:D.setdefault(i,j)
assert len(D)==65536
d[4]=D
nrow=0;phase=Counter();seen=set()
with (Path(__file__).parent/'cubes.csv').open(encoding='utf-8-sig') as f:
    for r in csv.DictReader(f):
        s=r['pattern'];w=s.count('1');k=w+s.count('0');n=len(s);t=int(r['target'])
        assert s not in seen and 1<=n<=5 and set(s)<=set('01*') and k
        seen.add(s)
        assert t==sum(1<<i for i in range(2**n) if all(c=='*' or int(c)==(i>>j&1) for j,c in enumerate(s)))
        a,b=2*(2*k-w-1).bit_length(),1+2*(k-1).bit_length()
        hp=min(a,b);hn=hp-1 if k>1 else w
        assert (hp,hn)==(int(r['d_one']),int(r['d_zero']))
        if n<=4:assert (hp,hn)==(d[n][t],d[n][((1<<2**n)-1)^t])
        nrow+=1;phase[n]+=1
assert nrow==358
print('patterns',dict(phase),'358 patterns, 716 comparisons. n=5 uses archived depths.')
delta=layers(2,[0,15,3,12,10])
pairs={13:(3,10),7:(10,12),14:(3,13),8:(7,7),11:(7,12),2:(13,13),9:(7,14),4:(11,11),6:(11,13),1:(14,14)}
time={3:0,12:0,10:0}
for v,(a,b) in pairs.items():
    time[v]=1+max(time[a],time[b])
    assert v==15^(a&b) and time[v]==delta[v]
def run(h,u,z):
    return sum(((h>>(((u>>r)&1)+2*((z>>r)&1)))&1)<<r for r in range(8))
histo=Counter();matches=0;cases=set()
for z in (170,204,240):
    x,y=[i for i in (170,204,240) if i!=z]
    for f,g in it.product(pairs,repeat=2):
        u=run(f,x,y);h=run(g,u,z);k=d[3][u];depth=k+delta[g]
        assert k==d[2][f] and depth>=d[3][h]
        cases.add((u,h));histo[depth]+=1;matches+=int(d[3][h]==depth)
        for t in (0,255,u):
            w={3:255^z,12:z,10:t}
            for v,(a,b) in pairs.items():w[v]=255^(w[a]&w[b])
            assert w[g]==run(g,t,z)
            if t==u:assert len(set(w.values()))==len(w)
assert len(cases)==300 and matches==138 and [histo[i] for i in range(2,7)]==[6,36,90,108,60]
print('depth',sorted(histo.items()),'no penalty',matches)
