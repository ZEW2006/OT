"""All depths, and all failures of parent selection under (x y).
Run with standard-library Python 3.10+. Mask bit i uses i=x+2*y+4*z+... .
"""
import time
from itertools import combinations_with_replacement

def zeta(a, sign):
    k=1
    while k<len(a):
        for start in range(k, len(a), 2*k):
            for i in range(start, start+k):
                a[i]+=sign*a[i-k]
        k*=2

def images(prev,U):
    # NAND is union of zero sets. Square counts ordered pairs incl diagonals.
    a=[0]*(U+1)
    for p in prev: a[U^p]=1
    zeta(a,1)
    for i,t in enumerate(a): a[i]=t*t
    zeta(a,-1)
    assert min(a)>=0 and sum(a)==len(prev)**2
    return {i for i,t in enumerate(a) if t}

def check(n):
    m=2**n
    U=2**m-1
    X={sum(1<<i for i in range(m) if (i>>j)&1) for j in range(n)}
    mask=U//15
    def s(f):
        return (f&(mask*9)) | ((f&(mask*2))<<1) | ((f&(mask*4))>>1)
    assert {s(x) for x in X}==X
    assert all(s(s(f))==f for f in range(U+1))
    T=set(X)
    level=0
    obstacles=set()
    target=15 if n==2 else (U//255)*121
    extra={0x117f,0x171f,0x6eee,0x7ff0} if n==4 else set()
    print('n',n,'depth 0 size',len(X),flush=True)
    while len(T)<U+1:
        level+=1
        F={p for p in T if s(p)==p}
        layer=images(T,U)-T
        fixed=images(F,U)|{U^(p&s(p)) for p in T}
        bad={f for f in layer if f==s(f)}-fixed
        assert layer
        print('depth',level,'added',len(layer),'total',len(T|layer),
              'fixed outputs',sum(f==s(f) for f in layer),'obstacles',len(bad),
              'sample',list(map(hex,sorted(bad)[:6])),flush=True)
        if target in layer or extra&layer:
            for f in sorted(({target}|extra)&layer):
                viable=sorted(p for p in T if p&(U^f)==(U^f))
                pairs=[(a,b) for a,b in combinations_with_replacement(viable,2)
                       if U^(a&b)==f]
                assert f in bad and pairs
                assert all(sorted((s(a),s(b)))!=[a,b] for a,b in pairs)
                print(' witness',hex(f),'depth',level,'eligible',len(viable),
                      'all parents',[(hex(a),hex(b)) for a,b in pairs])
        obstacles.update(bad)
        T.update(layer)
    assert target in obstacles and extra<=obstacles
    print('all obstacles',len(obstacles),'minimum labels',n-1,flush=True)

if __name__=='__main__':
    started=time.perf_counter()
    for n in (2,3,4): check(n)
    print('seconds',round(time.perf_counter()-started,3))
