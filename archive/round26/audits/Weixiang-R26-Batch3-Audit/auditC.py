"""Rebuild C's 18,000 public replacement observations. Apply the same tests to two newer A tables."""
from pathlib import Path
from functools import lru_cache
from itertools import product
import struct,csv,json,hashlib,collections
base=Path('WX26')
A=base/'A/R26-A'
C=base/'C/R26-C/batch3'
V=C/'value'
def csvdata(path):
    with path.open(encoding='utf-8-sig',newline='')as x:return list(csv.DictReader(x))
def get(p):return json.loads(p.read_bytes())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def lines(p):return [json.loads(x) for x in p.read_text(encoding='utf-8-sig').splitlines()]
frozen=base/'B/R26-B/freeze-01/R26-B.1.zip'
assert sha(frozen)=='1a3830a79f893f83b6bd9c60134bfd5c2057ee31eecd3e73c55a58c8caac0ec9'
f=get(C/'formal-status.json')
assert f['formal_authors']==f['formal_submissions']==f['formal_chains']==0
assert len(f['planned_tasks'])==12 and all(q['full_chain_pass'] is None for q in f['planned_tasks'])
print('Formal trial not run. Frozen B release verified.',frozen.name)
exp={x['key']:x['valid'] for x in lines(C/'maintenance/expected.jsonl')}
act={x['key']:x['mark']for x in lines(C/'maintenance/actual.jsonl')}
assert len(act)==len(exp)==82 and act.keys()==exp.keys()
exp={k:v for k,v in exp.items() if not k.startswith('fixed-') and '-after-' not in k}
act={k:act[k] for k in exp}
assert len(act)==len(exp)==48 and sum(exp.values())==18 and act.keys()==exp.keys()
for m,want in [('P_output',(24,0)),('B_output',(24,0)),('B_strict_explicit',(2,12)),('P_full_explicit',(0,0)),('B_staged_explicit',(0,0))]:
    assert all(type(x[m]) is bool for x in act.values())
    found=sum(not v and act[k][m] for k,v in exp.items()),sum(v and not act[k][m] for k,v in exp.items())
    print(m,'missed, false rejects',found)
    assert found==want
I=(170,204,240)
meta=get(V/'inputs.json')
for key in ('R','W','base'):
    assert sha(base/meta[key]['path'])==meta[key]['sha256']
def tab(p,x='a',y='b'):
    return {int(r['t']):(int(r[x]),int(r[y]))for r in csvdata(p) if int(r['t'])not in I}
W=base/meta['W']['path']
tables={'O':{n:(a,b)for n,(d,_,a,b)in enumerate(struct.iter_unpack('<BHHH',(base/meta['base']['path']).read_bytes()))if d},
        'R':tab(base/meta['R']['path']),'W1':tab(W,'a1','b1'),'W2':tab(W,'a2','b2'),
        'repair_all':tab(A/'phase3/core/repair_all.csv'),'min_ret_preserve':tab(A/'phase3/core/min_ret_preserve.csv')}
def lift(G,x,y):
    return sum(((G>>(((x>>i)&1)+2*((y>>i)&1)))&1)<<i for i in range(8))
sens=[t for t in range(16) if all(any((t>>i^t>>(i^s))&1 for i in range(4)) for s in (1,2))]
rows=csvdata(V/'replacements.csv')
record={(r['table'],int(r['i']),int(r['F1'])):r for r in rows}
assert len(record)==len(rows)==18000
passed={};present={};universal={}
for name,tab in tables.items():
    passed[name]=set();present[name]=set();universal[name]=set()
    assert len(tab)==253 and all(255^(a&b)==t for t,(a,b) in tab.items())
    @lru_cache(None)
    def reach(n):
        if n in I:return set()
        x,y=tab[n]
        return {x,y}|reach(x)|reach(y)
    @lru_cache(None)
    def evalcut(n,f,u):
        if n==f:return u
        if n in I:return n
        a,b=tab[n]
        return 255^(evalcut(a,f,u)&evalcut(b,f,u))
    called=exact=solved=regressions=missed=0
    for i,(z,F,G)in enumerate(product(I,sens,sens),1):
        x,y=[w for w in I if w!=z]
        f=lift(F,x,y);H=lift(G,f,z)
        usable=f in reach(H)
        called+=usable
        if usable:present[name].add(i)
        ok=0
        for F1 in range(16):
            if F1==F:continue
            u=lift(F1,x,y)
            goal=lift(G,u,z)
            answer=evalcut(H,f,u)
            if name in ('O','R','W1','W2'):
                r=record[name,i,F1]
                assert [int(r[k])for k in ('L','H','F','L1','want','python','staged','rebuilt')]==[f,H,F,u,goal,goal,goal,goal]
                assert r['local']==(str(answer) if usable else '')
                assert int(r['ok'])==(usable and goal==answer)
            if usable:
                ok+=goal==answer
                if goal==answer:passed[name].add((i,F1))
                regressions+=bool((H^answer)&~(H^goal))
                missed+=((goal^answer)&(H^goal)).bit_count()
        solved+=ok
        exact+=ok==15
        if ok==15:universal[name].add(i)
        assert (ok==15)==all(evalcut(H,f,u)==lift(G,u,z)for u in (0,255))
    print(name,'present',called,'all 15 correct',exact,'local successes',solved,'/',called*15,'missed bits',missed,'cases with regressions',regressions)
print('PASS 18000 original slots and 9000 new slots. Same 4500 demands on six tables.')
for name in ('repair_all','min_ret_preserve'):
    for label,x in [('interfaces',present),('universal',universal),('individual replacements',passed)]:
        gained=x[name]-x['R'];lost=x['R']-x[name]
        print(name,label,'gained',len(gained),'lost',len(lost),'first gain/loss',min(gained,default=None),min(lost,default=None))

