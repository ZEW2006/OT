"""Bounded constructor for atomic inventory sequences with one shared quantity."""
import sys,itertools,json,functools
from types import MappingProxyType
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from registry.runtime import Catalog,Refusal,ROLES,POINTS,PORTS,OUT
from registry.verify import proposals

NAMES={'1':'v1','2':'v2','3':'refill'}
COST={'1':2,'2':3,'3':1}
def words():
    for size in range(1,9):
        for digits in itertools.product(NAMES,repeat=size):
            yield ''.join(digits)

def signature(word,capacity=3):
    """Atomic failure discards internal effects. Prefix extremes include zero."""
    if type(capacity)!=int or capacity<1:raise ValueError('capacity must be a positive integer')
    if not isinstance(word,str) or not 1<=len(word)<=8 or any(k not in NAMES for k in word):
        raise ValueError('expected 1..8 symbols from 1,2,3')
    lo=hi=pos=price=0
    for k in word:
        pos+=1 if k=='3' else -1
        lo=min(pos,lo);hi=max(pos,hi);price+=COST[k]
    return (word.count('1')==len(word),price,None if hi-lo>capacity else (lo,hi,pos))

@functools.lru_cache(maxsize=2)
def index(portable=False):
    d={}
    for w in words():d.setdefault(signature(w,8 if portable else 3),w)
    return MappingProxyType(d)

def normal(word,portable=False):
    return index(portable)[signature(word,8 if portable else 3)]

def approval(name,key):
    clerk,fee,shape=key
    rows=[]
    for s,q in POINTS:
        if q==0:rows.append([s,True])
        elif shape is None:rows.append([s,False])
        else:
            lo,hi,delta=shape
            ok=s+lo*q>=0 and s+hi*q<=3
            rows.append([s+q*delta if ok else s,ok])
    return dict(version=name,ports=list(PORTS),outputs=list(OUT),fee=fee,
                roles=['clerk','admin'] if clerk else ['admin'],rows=rows)

def sequence(name,w):
    return dict(kind='sequence',version=name,calls=[NAMES[k] for k in w])

def propose(word,name='candidate',*,portable=False):
    w=normal(word,portable)
    if len(w)==1:return {'reuse':NAMES[w]}
    return {'candidate':sequence(name,w),'approval':approval(name,signature(w))}

def base():
    c=Catalog();c.upgrade()
    c.install(*proposals()[:2])
    return c

def audit():
    c=base();deps={k:c._get(n) for k,n in NAMES.items()}
    # Direct interpreter with actual compiled transitions. No prefix extrema.
    observed={};predicted={};groups={}
    for w in words():
        cost=sum(deps[k].fee for k in w)
        roles=tuple(r for r in ROLES if all(r in deps[k].roles for k in w))
        rows=[]
        for s,q in POINTS:
            value=s
            for k in w:
                value,ok=deps[k].transition(value,q)
                if not ok:
                    value=s;break
            rows.append((value,ok))
        behavior=(roles,cost,tuple(rows))
        sig=signature(w)
        assert observed.setdefault(behavior,sig)==sig
        assert predicted.setdefault(sig,behavior)==behavior
        groups.setdefault(behavior,[]).append(w)
    largest=0;different=0;first=None;expanded=0;aliases=0
    variants=[]
    by_reverse={}
    for w in reversed(list(words())):
        key=signature(w)
        by_reverse[key]=min(w,by_reverse.get(key,w),key=lambda v:(len(v),v))
    for (roles,fee,rows),group in groups.items():
        shortest=min(group,key=lambda w:(len(w),w))
        longest=max(group,key=lambda w:(len(w),w))
        aliases+=int(len(group)>1)
        assert by_reverse[signature(shortest)]==shortest
        assert all(normal(w)==shortest and normal(normal(w))==shortest for w in group)
        if len(shortest)!=len(longest):
            different+=1
            expanded+=sum(len(w)>len(shortest) for w in group)
            worst=len(longest)-len(shortest)
            largest=max(largest,worst)
            first_long=next(w for w in group if len(w)>len(shortest))
            first=min(first or (20,20,'',''),(len(first_long),len(shortest),shortest,first_long))
        p=propose(shortest)
        if 'candidate' in p:
            # Install each representative in a separate copy of the initial catalogue.
            copy=object.__new__(Catalog)
            copy._versions=dict(c._versions);copy._active=c._active
            copy.install(p['candidate'],p['approval'])
            actual=copy._get('candidate')
        else:actual=c._get(p['reuse'])
        assert actual.roles==roles and actual.fee==fee
        assert tuple(actual.transition(s,q) for s,q in POINTS)==rows
        variants.append(dict(normal=shortest,longest=longest,aliases_including_self=len(group),
                             fee=fee,roles=roles,shape=signature(shortest)[2]))
    _,_,short,long=first
    assert (short,long)==('222','11131')
    order=[]
    for w,v in [(short,long),(long,short)]:
        cat=base();cat.install(sequence('first',w),approval('first',signature(w)))
        try:cat.install(sequence('second',v),approval('second',signature(v)))
        except Refusal as e:assert e.code=='SAME_IDENTITY'
        else:raise AssertionError('expected collision')
        session=cat.open(3,'first')
        event=session.invoke('admin',1,9)
        assert (event['status'],event['after'],event['remaining'])==('OK',0,0)
        order.append(dict(accepted=w,blocked=v,normalized=normal(w),event=event))
    return dict(programs=len(list(words())),classes=len(groups),nontrivial_classes=aliases,
                different_lengths=different,nonminimal_programs=expanded,max_gap=largest,
                arrival_orders=order,representatives=variants)

if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required')
    if len(sys.argv)>1 and not sys.argv[1].startswith('-'):
        word=sys.argv[1];portable='--portable' in sys.argv[2:]
        print(json.dumps(dict(normal=normal(word,portable),**propose(word,portable=portable)),indent=2))
    else:
        data=audit();path=HERE/'canonical.json'
        raw=json.dumps(data,indent=2,ensure_ascii=False)+'\n'
        if '--save' in sys.argv:path.write_text(raw,encoding='utf8')
        assert path.read_text(encoding='utf8')==raw
        print('PASS', {k:v for k,v in data.items() if isinstance(v,int)})
