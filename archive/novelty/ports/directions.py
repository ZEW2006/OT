"""Independent verifier. Python + NumPy. Compare edges of permutation fibers.
No project inputs. Run with python -B directions.py
Rows give fixed/adaptive forward, fixed/adaptive reverse, fixed/adaptive mixed.
"""
import numpy as np
import itertools as it
from collections import Counter
from functools import lru_cache

def solve(n):
    P=list(it.permutations(range(n)))
    product=1<<n
    full=(1<<product)-1
    base=np.arange(full+1,dtype=np.uint16)
    # Transform rows of every truth table, retaining the least member as representative.
    renamed=[]
    for p in P:
        pos=[sum(((r>>i)&1)<<p[i] for i in range(n)) for r in range(product)]
        image=np.zeros_like(base)
        for r,s in enumerate(pos): image |= ((base>>r)&1)<<s
        renamed.append(image)
    canon=np.min(renamed,axis=0)
    reps=np.nonzero(canon==base)[0]
    cols=np.array(renamed)[:,reps]
    questions=[list(t)+[t.index(x) for x in range(n)]for t in P]
    # Each queried answer fixes one matching edge. Transposition edges inside
    # a transcript connect all completions, so it suffices to hit bichromatic ones.
    edges=[(i,j) for i,j in it.combinations(range(len(P)),2)
           if sum(u!=v for u,v in zip(P[i],P[j]))==2]
    change=[sum(1<<k for k,(i,j) in enumerate(edges) if questions[i][q]!=questions[j][q])
            for q in range(2*n)]
    survive=[[sum(1<<k for k,(i,j) in enumerate(edges)
              if questions[i][q]==questions[j][q]==a)
              for a in range(n)]for q in range(2*n)]
    @lru_cache(maxsize=200000)
    def estimate(b):
        if b==0:return 0
        def classify(m):
            tests=m
            if any((b & ~change[i])==0 for i in tests):return 5
            if n<=3 or any((b & ~(change[i]|change[j]))==0 for i,j in it.combinations(tests,2)):
                return 10
            if any(all(any((b & wa & ~change[j])==0 for j in tests)for wa in survive[i]) for i in tests):
                return 14
            return 15
        return (classify(range(n))<<8) | (classify(range(n,2*n))<<4) | classify(range(2*n))
    counts=Counter()
    if n==1:return Counter({0:len(reps)**2})
    for start in range(0,len(reps),32):
        X=reps[start:start+32].astype(np.uint16)
        outputs=canon[full^(X[None,:,None]&cols[:,None,:])]
        diff=np.array([outputs[i]!=outputs[j]for i,j in edges],dtype='B')
        packed=np.packbits(diff,axis=0,bitorder='little').reshape((len(edges)+7)//8,-1).T.copy()
        vals,mult=np.unique(packed.view('V'+str(packed.shape[1])).ravel(),return_counts=True)
        for v,c in zip(vals,mult): counts[estimate(int.from_bytes(v.tobytes(),'little'))]+=int(c)
    assert sum(counts.values())==len(reps)**2
    return counts
if __name__=='__main__':
    for n in range(1,5):
        r=solve(n)
        for x,c in sorted(r.items()):
            print(n,x>>10,(x>>8)&3,(x>>6)&3,(x>>4)&3,(x>>2)&3,x&3,c,flush=True)
