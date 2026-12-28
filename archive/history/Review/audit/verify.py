"""Exact checker for a staged reverse unit propagation (RUP) certificate.
Uses only Python stdlib by default. --minisat selects a second propagation engine.
No optimizing solver, learned-clause trust, or floating-point tolerance is needed.
"""
from formula import *
class Pure:
    def __init__(self):
        self.watches=co.defaultdict(list)
        self.true=set()
        self.trail=[]
        self.failed=False
    def propagate(self,lits):
        # Return True exactly when unit propagation under these literals conflicts.
        if self.failed:return True
        T=self.true; Q=self.trail; i=len(Q)
        def enqueue(l):
            if -l in T:return False
            if l not in T:T.add(l);Q.append(l)
            return True
        for l in lits:
            if not enqueue(l):return True
        while i<len(Q):
            f=-Q[i];i+=1
            bag=self.watches[f];j=0
            while j<len(bag):
                c=bag[j]
                if c[0]==f:c[0],c[1]=c[1],c[0]
                assert c[1]==f
                if c[0] in T:
                    j+=1;continue
                for pos in range(2,len(c)):
                    if -c[pos] not in T:
                        c[1],c[pos]=c[pos],c[1]
                        self.watches[c[1]].append(c)
                        bag[j]=bag[-1];bag.pop()
                        break
                else:
                    if not enqueue(c[0]):return True
                    j+=1
        return False
    def add(self,clause):
        if self.failed:return
        if any(x in self.true for x in clause):return
        row=list(dict.fromkeys(x for x in clause if -x not in self.true))
        if not row:self.failed=True
        elif len(row)==1:self.failed=self.propagate(row)
        else:
            for l in row[:2]:self.watches[l].append(row)
    def conflict(self,clause):
        saved=len(self.trail)
        answer=self.propagate([-x for x in clause])
        while len(self.trail)>saved:self.true.remove(self.trail.pop())
        return answer
class Second:
    def __init__(self):
        from pysat.solvers import Minisat22
        self.s=Minisat22();self.failed=False
    def add(self,c):
        if not self.failed:self.failed=not self.s.add_clause(c,no_return=False)
    def conflict(self,c):
        return self.failed or not self.s.propagate(assumptions=[-v for v in c])[0]
class Check(Formula):
    def __init__(self,engine):
        super().__init__()
        self.engine=engine
        self.add=engine.add
        self.lemma=0
    def checkstep(self,i,step):
        learned,core=step
        for j,row in enumerate(learned+[core]):
            assert all(type(x) is int and 0<abs(x)<=self.idx for x in row)
            if not self.engine.conflict(row):
                raise ValueError(('invalid deduction',i,j,len(learned),row[:12]))
            if j<len(learned):self.add(row);self.lemma+=1
        print('verified step',i,'learned',len(learned),'core',len(core),'elapsed',round(time.monotonic()-start,2),flush=True)
        return core
    def pay(self,fees,steps,offset):
        for i,step in enumerate(steps,offset):
            core=self.checkstep(i,step)
            fees=self.charge(fees,core)
        # Retain only equality cases of the bound just verified.
        for x in fees:self.add([-x])
        assert not self.engine.failed
    def run(self,steps):
        assert len(steps)==44
        self.pay(self.start(),steps[:31],1)
        print('C >=',sum(m.values())+31)
        self.pay(self.second(),steps[31:43],32)
        print('At C=1856: E >=',506-(83-12))
        self.outside()
        assert self.checkstep(44,steps[43])==[]
        print('PASS: exact support 604; RUP lemmas',self.lemma,'+ 43 cores + final contradiction')
if __name__=='__main__':
    with gzip.open(certfile,'rt',encoding='ascii') as f:steps=json.load(f)
    engine=Second() if '--minisat' in sys.argv else Pure()
    print('Checking with',type(engine).__name__)
    Check(engine).run(steps)
