"""Primary implementation. Read no model output or answers here."""
from pathlib import Path
import sys,json,itertools
from collections import Counter
from copy import deepcopy
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import wx3 as w
if not __debug__:raise SystemExit('Assertions required')
def spec(inputs,lets,outs,requirements):
    return dict(version='WX3',inputs=inputs,let=lets,outputs=outs,keep=requirements)
def req(k,expr,to,g=None):
    return {'name':k,'as':k,'meaning':expr,'output':to,'level':'effect' if g is None else 'barrier','outer':g}
def OR(a,b):return ['or',a,b]
def rejected(src,code):
    try:w.compile_program(src)
    except w.Reject as e:
        assert e.code==code,(e.code,code)
        return e.detail
    raise AssertionError(code)

def bx1():
    points='pqr'
    a=spec([['x','bool'],['z','bool']],[[k,'x'] for k in points],
           [['out',OR(OR('p','q'),'r')]],[req(k,'x','out') for k in points])
    a['joint']=[dict(points=[x,y],output='out',outer=OR('x',OR('$'+x,'$'+y))) for x,y in itertools.combinations(points,2)]
    b=deepcopy(a);b['outputs'][0][1]=OR('x',b['outputs'][0][1])
    p,q=map(w.compile_program,[a,b])
    assert p['contract_id']==q['contract_id']
    records=[];deltas=Counter(); totals=Counter()
    for n in range(4):
        for members in itertools.combinations(points,n):
            for values in itertools.product([False,True],repeat=n):
                force=dict(zip(members,values))
                for row in w.all_rows(a['inputs']):
                    x,y=(w.intervene(program,row,force) for program in (p,q))
                    assert x['cuts']==y['cuts']
                    diff=x['outputs']!=y['outputs']
                    assert diff==bool(n==3 and row['x'] and not any(values))
                    totals[n]+=1; deltas[n]+=diff
                    records.append([row,force,x['outputs'],y['outputs']])
    g=dict(output='out',points=list(points),outer=OR(OR('$p','$q'),'$r'))
    a['joint'].append(g);b['joint'].append(g)
    w.compile_program(a)
    gap=rejected(b,'JOINT_RESPONSE')
    fibers=Counter()
    for mask in range(1,256):
        support={x for x in range(8) if mask>>x&1}
        missing={u for u in range(8) if all((u^x)==7 for x in support)}
        reachable=set()
        for x in support:
            for i in (1,2,4):reachable|={u for u in range(8) if x&i==u&i}
        assert missing==set(range(8))-reachable
        assert len(missing)==int(len(support)==1)
        fibers[len(missing)]+=1
    return dict(rows=totals,differences=deltas,missing_fibers=fibers,first=gap,traces=records,sources=[a,b])

def successors(s):
    return {15^(x&y) for x,y in itertools.combinations_with_replacement(sorted(s),2)}
def search(s,goals,designated=False):
    layer={frozenset(s)}
    log=[]
    for k in range(12):
        feasible=sum(goals<=(successors(i) if designated else i) for i in layer)
        log.append([k,len(layer),feasible])
        if feasible:return k,log
        layer={i|{x} for i in layer for x in successors(i)-i}
    raise AssertionError()
def bx3():
    plain={10,12}
    k,trace=search(plain,{1,6},True)
    # Truth order low bit = r (or s), high bit = c.
    solo=[search(plain,{i})[0] for i in (4,14)]
    free=[search(plain|{0,3,15},{i})[0] for i in (4,14)]
    down=min(sum(solo),1+sum(free))
    src=spec([[x,'bool'] for x in 'abc'],
             [['busy',OR('a','b')],['r',['not','busy']],['s',['and','busy',['nand','a','b']]]],
             [['y',['and',['not','r'],'c']],['z',OR('s','c')]],
             [req('r',['not',OR('a','b')],'y',['and',['not','$'],'c']),
              req('s',['xor','a','b'],'z',OR('$','c'))])
    p=w.compile_program(src)
    assert k+2+down==p['cost']['gates']==13 and p['cost']['depth']==6
    rows=[]
    for v in w.all_rows(p['inputs']):
        for u,t in itertools.product((False,True),repeat=2):
            answer=w.intervene(p,v,{'r':u,'s':t})['outputs']
            assert answer=={'y':not u and v['c'],'z':t or v['c']}
            rows.append([v,u,t,answer])
    broken=deepcopy(src);broken['outputs'][0][1]=['and','busy','c']
    assert w.diagnose(broken)['functions']==p['functions']
    bad=rejected(broken,'NOT_ANCESTOR')
    return dict(helper_states=trace,unshared=solo,free_c_only=free,lower=k+2+down,upper=p['cost']['gates'],
                depth=p['cost']['depth'],source=src,plan=p,broken=broken,rejected=bad,forced=rows)

def bx4():
    zero=['lit','u3',0]
    mid=['mux','c',['wide','a','b'],zero]
    a=spec([['a','u2'],['b','u2'],['c','bool']],[['w',mid]],[['answer',['add','w',zero]]],
           [req('w',mid,'answer','$')])
    b=deepcopy(a)
    b['outputs'][0][1]=['mux',['eq','w',['lit','u3',7]],zero,'w']
    p=w.compile_program(a)
    d=w.diagnose(b)
    assert d['behavior_id']==p['behavior_id'] and d['points']==p['points']
    assert not d['reports'][0]['bypass'] and set(p['points']['w']['truth'])==set(range(7))
    bad=rejected(b,'WRONG_RESPONSE')
    observed=deepcopy(b);observed['keep'][0]['level']='effect'
    q=w.compile_program(observed)
    delta=Counter()
    for row in w.all_rows(a['inputs']):
        assert w.run(p,row)==w.run(q,row)
        for v in range(8):
            x,y=(w.intervene(plan,row,{'w':v})['outputs']['answer'] for plan in (p,q))
            assert x==v and y==(v if v!=7 else 0)
            delta[v]+=int(x!=y)
    return dict(natural=32,reachable=224,full=256,errors_by_value=delta,first=bad,sources=[a,b,observed])
print(json.dumps(dict(BX01=bx1(),BX03=bx3(),BX04=bx4()),indent=2,ensure_ascii=False))
