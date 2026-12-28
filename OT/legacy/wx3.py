"""WX3.1: bounded typed data-flow language, compiler and one-pass register machine.
No source evaluation, implicit application callbacks, or imports from legacy engines.
"""
import json
import re
import sys
import argparse
import hashlib
from pathlib import Path
from collections import Counter, deque

VERSION = 'WX3.1'
WIDTH = {'bool':1, 'u2':2, 'u3':3, 'u4':4}
LEVELS = ('path','effect','response','barrier')
LIMIT = 8


class Reject(ValueError):
    def __init__(self,code,detail):
        self.code,self.detail=code,detail
        super().__init__(str(code)+' '+str(detail))


def require(ok,code,detail):
    if not ok: raise Reject(code,detail)


def enc(obj):
    return json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False)


def digest(obj):
    return hashlib.sha256(enc(obj).encode('utf8')).hexdigest()


def loads(data):
    def unique(items):
        out={}
        for k,v in items:
            require(k not in out,'DUPLICATE_KEY',k)
            out[k]=v
        return out
    return json.loads(data,object_pairs_hook=unique)


def name(s):
    require(type(s) is str and re.fullmatch('[a-zA-Z_][a-zA-Z_0-9]{0,47}',s),'NAME',s)
    return s


def pairs(xs,what,low,high):
    require(type(xs) is list and low<=len(xs)<=high,'COUNT',what)
    seen=set()
    for x in xs:
        require(type(x) is list and len(x)==2,'PAIR',what)
        k=name(x[0])
        require(k not in seen,'DUPLICATE_NAME',k)
        seen.add(k)
    return xs


def checkval(t,x,where):
    if t=='bool': ok=type(x) is bool
    else: ok=type(x) is int and 0<=x<1<<WIDTH[t]
    require(ok,'VALUE_TYPE',dict(at=where,expected=t,actual=x))
    return x


def typed(t,v):
    return bool(v) if t=='bool' else v


def all_rows(inputs):
    shifts=[]; w=0
    for k,t in inputs:
        shifts.append((k,t,w,(1<<WIDTH[t])-1))
        w+=WIDTH[t]
    require(1<=w<=LIMIT,'INPUT_WIDTH',w)
    return [{k:typed(t,(n>>offset)&mask) for k,t,offset,mask in shifts} for n in range(1<<w)]


def references(e):
    if type(e) is str: return {e}
    if type(e) is list and e and e[0]!='lit':
        return set().union(*(references(x) for x in e[1:]))
    return set()


def reference(e,env):
    """Independent scalar operations for source, declarations, and outer specifications."""
    if type(e) is str:return env[e]
    if type(e) is bool:return e
    op=e[0]
    if op=='lit':return e[2]
    x=reference(e[1],env)
    if op=='not':return not x
    if op=='bit':return bool((x>>e[2])&1)
    if op=='mux':return reference(e[2 if x else 3],env)
    y=reference(e[2],env)
    if op=='nand':return not(x and y)
    if op=='and':return x and y
    if op=='or':return x or y
    if op=='xor':return x!=y
    if op=='lt':return x<y
    if op=='eq':return x==y
    if op=='wide':return x+y
    if op=='add':return (x+y)%(1<<env.width(e[1]))
    raise Reject('OP',op)


class Env(dict):
    def __init__(self,vals,types):
        super().__init__(vals)
        self.types=types
    def width(self,e):
        if type(e) is str:return WIDTH[self.types[e]]
        if type(e) is bool:return 1
        if e[0]=='lit':return WIDTH[e[1]]
        if e[0]=='mux':return self.width(e[2])
        return self.width(e[1])+(e[0]=='wide')


class Net:
    """The only edge constructors. Each incoming bit refers to an older slot."""
    def __init__(self):
        self.nodes=[]
        self.index={}
    def node(self,*record):
        if record not in self.index:
            require(len(self.nodes)<4096,'GRAPH_LIMIT',4096)
            self.index[record]=len(self.nodes)
            self.nodes.append(record)
        return self.index[record]
    def nand(self,x,y):return self.node('N',min(x,y),max(x,y))
    def inv(self,x):return self.nand(x,x)
    def both(self,x,y):return self.inv(self.nand(x,y))
    def either(self,x,y):return self.nand(self.inv(x),self.inv(y))
    def xor(self,x,y):
        k=self.nand(x,y)
        return self.nand(self.nand(k,x),self.nand(k,y))
    def mux(self,c,y,n):
        return self.nand(self.nand(c,y),self.nand(self.inv(c),n))
    def add(self,x,y,wide):
        carry=None; out=[]
        for a,b in zip(x,y):
            z=self.xor(a,b)
            out.append(z if carry is None else self.xor(z,carry))
            carry=self.both(a,b) if carry is None else self.nand(self.nand(a,b),self.nand(z,carry))
        return out+([carry] if wide else [])
    def expr(self,e,env,depth=0):
        require(depth<=64,'EXPR_DEPTH',depth)
        if type(e) is str:
            require(e in env,'UNBOUND',e)
            return env[e]
        if type(e) is bool:return 'bool',[self.node('K',int(e))]
        require(type(e) is list and e and type(e[0]) is str,'EXPR',e)
        op=e[0]
        arities={'lit':2,'bit':2,'not':1,'and':2,'or':2,'nand':2,'xor':2,'lt':2,'eq':2,
                 'add':2,'wide':2,'mux':3}
        require(op in arities,'OP',op)
        require(len(e)==arities[op]+1,'ARITY',op)
        if op=='lit':
            t=e[1]
            require(type(t) is str and t in WIDTH,'LITERAL',t)
            v=checkval(t,e[2],op)
            return t,[self.node('K',(int(v)>>j)&1) for j in range(WIDTH[t])]
        def arg(i):return self.expr(e[i],env,depth+1)
        t,x=arg(1)
        if op=='bit':
            j=e[2]
            require(t!='bool' and type(j) is int and 0<=j<len(x),'BIT',j)
            return 'bool',[x[j]]
        if op=='not':
            require(t=='bool','BOOL',op)
            return t,[self.inv(x[0])]
        u,y=arg(2)
        if op=='mux':
            v,z=arg(3)
            require(t=='bool' and u==v,'MUX_TYPE',[t,u,v])
            return u,[self.mux(x[0],a,b) for a,b in zip(y,z)]
        require(t==u,'TYPE_MISMATCH',[op,t,u])
        if op in ('and','or','nand','xor'):
            require(t=='bool','BOOL',op)
            return t,[{'and':self.both,'or':self.either,'nand':self.nand,'xor':self.xor}[op](x[0],y[0])]
        if op=='eq':
            same=[self.inv(self.xor(a,b)) for a,b in zip(x,y)]
            result=same[0]
            for bit in same[1:]:result=self.both(result,bit)
            return 'bool',[result]
        require(t!='bool','INTEGER',op)
        if op=='lt':
            result=self.both(self.inv(x[0]),y[0])
            for a,b in zip(x[1:],y[1:]):
                result=self.mux(self.xor(a,b),b,result)
            return 'bool',[result]
        require(op!='wide' or len(x)<4,'WIDTH_OVERFLOW',t)
        bits=self.add(x,y,op=='wide')
        return 'u'+str(len(bits)),bits
    def canonical(self,inputs,cuts,outputs):
        # Prune unreachable expressions. Number equal-height nodes by remapped operands.
        live=set()
        stack=[i for _,_,v in cuts+outputs for i in v]
        while stack:
            i=stack.pop()
            if i in live:continue
            live.add(i)
            stack.extend(parents(self.nodes[i]))
        heights={}
        groups={}
        for i,n in enumerate(self.nodes):
            if n[0]=='IN':live.add(i)
            if i in live:
                h=1+max((heights[x] for x in parents(n)),default=-1)
                heights[i]=h
                groups.setdefault(h,[]).append(i)
        remap={}; code=[]
        def rewrite(op):
            if op[0]=='N':return ['N',*sorted(remap[x] for x in op[1:])]
            if op[0]=='C':return [*op[:3],remap[op[-1]]]
            return list(op)
        for layer in sorted(groups):
            for node,i in sorted((rewrite(self.nodes[i]),i) for i in groups[layer]):
                remap[i]=len(code)
                code.append(node)
        def ports(xs):return [[k,t,[remap[v] for v in vs]] for k,t,vs in xs]
        return dict(version=VERSION,inputs=inputs,nodes=code,cuts=ports(sorted(cuts)),outputs=ports(outputs))


def parents(n):
    if n[0]=='N':return n[1:]
    if n[0]=='C':return n[-1:]
    return ()


def measure(graph):
    delay=[]; users=Counter()
    for i,n in enumerate(graph['nodes']):
        upstream=set(parents(n))
        users.update(upstream)
        delay.append(max((delay[v] for v in upstream),default=0)+int(n[0]=='N'))
    gates=[i for i,n in enumerate(graph['nodes']) if n[0]=='N']
    return dict(gates=len(gates),depth=max(delay),shared=sum(users[i]>1 for i in gates),
                slots=len(delay),cut_bits=sum(len(r) for _,_,r in graph['cuts']),
                constant_bits=sum(n[0]=='K' for n in graph['nodes']),
                calls=1,host_bits=0,output_bits=sum(len(r) for _,_,r in graph['outputs']))


def _execute(graph,inputs,force=None):
    slots=[]
    for n in graph['nodes']:
        if n[0]=='IN':v=(int(inputs[n[1]])>>n[2])&1
        elif n[0]=='N':v=1-(slots[n[1]]&slots[n[2]])
        elif n[0]=='K':v=n[1]
        elif n[0]=='C':
            v=(int(force[n[1]])>>n[2])&1 if force and n[1] in force else slots[n[3]]
        else:raise Reject('INVALID_OPCODE',n[0])
        slots.append(v)
    def result(ports):
        return {k:typed(t,sum(slots[r]<<i for i,r in enumerate(rs))) for k,t,rs in ports}
    return dict(outputs=result(graph['outputs']),cuts=result(graph['cuts']))


def witness(graph,alias,target,old):
    """Find a real dependency through NAND and the first forbidden physical bypass."""
    code=graph['nodes']
    roots=next(v for name,t,v in graph['outputs'] if name==target)
    todo=deque(([r],False) for r in roots)
    seen=set(); path=[]; bypass=[]
    while todo:
        p,gate=todo.popleft()
        i=p[-1]; n=code[i]
        if (i,gate) in seen:continue
        seen.add((i,gate))
        if n[0]=='C' and n[1]==alias:
            if gate and not path:path=p
            continue
        if n[0]=='IN' and n[1] in old and not bypass:bypass=p
        for v in parents(n):todo.append((p+[v],gate or n[0]=='N'))
    return path,bypass

_COMPILER = object()

class Compiled(dict):
    """Only valid for trusted in-process execution. Deserialize via restore()."""
    def __init__(self,data,access=None):
        require(access is _COMPILER,'UNVERIFIED_PLAN','use restore')
        super().__init__(data)
        self.seal=enc(data)


def bind(plan):
    """Check at bind time. Execute a private immutable-by-construction copy thereafter."""
    require(isinstance(plan,Compiled) and enc(plan)==plan.seal,'UNVERIFIED_PLAN','restore(source, plan)')
    graph=loads(plan.seal)
    keys=set(k for k,t in graph['inputs'])
    def invoke(values):
        require(type(values) is dict and set(values)==keys,'ARGUMENTS',list(keys))
        for k,t in graph['inputs']:checkval(t,values[k],k)
        return _execute(graph,values)
    return invoke


def run(plan,inputs):
    return bind(plan)(inputs)


def validate(src):
    require(type(src) is dict and set(src)-{'joint'}=={'version','inputs','let','keep','outputs'},'SCHEMA','WX3')
    require(src['version']=='WX3','VERSION',src['version'])
    inputs=pairs(src['inputs'],'inputs',1,8)
    for k,t in inputs:require(type(t) is str and t in WIDTH,'PORT_TYPE',k)
    lets=pairs(src['let'],'let',0,96)
    outs=pairs(src['outputs'],'outputs',1,32)
    roles={k for k,t in inputs}
    local={k for k,e in lets}
    require(not roles&local,'SHADOW',sorted(roles&local))
    checks=src['keep']
    require(type(checks) is list and len(checks)<=48,'DECLARATIONS',48)
    aliases={}; declarations=set()
    for item in checks:
        require(type(item) is dict and {'name','as','meaning','output','level'}<=set(item)<=
                {'name','as','meaning','output','level','old','outer'},'CONTRACT_FIELDS','keep')
        k,alias,to=map(name,[item['name'],item['as'],item['output']])
        require(k in local,'MISSING_BINDING',k)
        require(to in dict(outs),'OUTPUT',to)
        require(alias not in roles and alias not in dict(outs),'PORT_COLLISION',alias)
        require(item['level'] in LEVELS,'LEVEL',item['level'])
        require(aliases.setdefault(k,alias)==alias and len(set(aliases.values()))==len(aliases),
                'ALIAS_CONFLICT',alias)
        require((alias,to) not in declarations,'DUPLICATE_CONTRACT',[alias,to])
        declarations.add((alias,to))
    return inputs,lets,outs,checks,aliases


def build(src):
    inputs,lets,outs,checks,aliases=validate(src)
    rows=all_rows(inputs)
    g=Net()
    roles={k:(t,[g.node('IN',k,j) for j in range(WIDTH[t])]) for k,t in inputs}
    wires=dict(roles)
    cuts=[]
    for k,e in lets:
        typ,ids=g.expr(e,wires)
        if k in aliases:
            ids=[g.node('C',aliases[k],j,x) for j,x in enumerate(ids)]
            cuts.append([aliases[k],typ,ids])
        wires[k]=typ,ids
    outputs=[[k,*g.expr(e,wires)] for k,e in outs]
    graph=g.canonical(inputs,cuts,outputs)
    types={key:v[0] for key,v in wires.items()}
    outtypes={k:t for k,t,_ in outputs}
    traces=[]
    for row in rows:
        env=Env(row,types)
        for k,e in lets:env[k]=reference(e,env)
        expected=dict(outputs={k:reference(e,env) for k,e in outs},
                      cuts={a:env[k] for k,a in aliases.items()})
        actual=_execute(graph,row)
        require(enc(expected)==enc(actual),'LOWERING_MISMATCH',row)
        traces.append(actual)
    def behavior(site,k,t):
        values=[v[site][k] for v in traces]
        return dict(type=t,truth=values,id=digest([inputs,t,values]))
    graph['functions']={k:behavior('outputs',k,t) for k,t,_ in outputs}
    graph['points']={k:behavior('cuts',k,t) for k,t,_ in cuts}
    graph['cost']=measure(graph)
    graph['output_shared_gates']=shared_dependencies(graph)
    graph['behavior_id']=digest([inputs,[[k,graph['functions'][k]['id']] for k,t,_ in outputs]])
    contracts=[]
    reports=[]
    for item in checks:
        k,alias,to,level=(item[x] for x in ['name','as','output','level'])
        typ=types[k]
        claimed=item['meaning']
        # The claim and outer function have no access to source locals.
        probe=Net()
        sandbox={r:(t,[probe.node('IN',r,j) for j in range(WIDTH[t])]) for r,t in inputs}
        claim_type,_=probe.expr(claimed,sandbox)
        require(claim_type==typ,'MEANING_TYPE',alias)
        values=graph['points'][alias]['truth']
        for i,row in enumerate(rows):
            want=reference(claimed,Env(row,dict(inputs)))
            require(values[i]==want,'MEANING_MISMATCH',
                    dict(point=alias,row=row,actual=values[i],expected=want))
        used=references(claimed)
        old=item.get('old',sorted(used))
        require(type(old) is list and all(type(a) is str and a in roles for a in old)
                and len(set(old))==len(old) and used<=set(old),'OLD_PORTS',alias)
        outer=item.get('outer')
        if outer is not None:
            scope=dict(sandbox)
            scope['$']=typ,[probe.node('IN','$',j) for j in range(WIDTH[typ])]
            ot,_=probe.expr(outer,scope)
            require(ot==outtypes[to],'OUTER_TYPE',alias)
        path,bypass=witness(graph,alias,to,set(old))
        masks=[]; wants=[]; first=None; changed=None
        for j in range(1<<WIDTH[typ]):
            val=typed(typ,j)
            col=[]; expected_col=[]
            for i,row in enumerate(rows):
                result=_execute(graph,row,{alias:val})['outputs'][to]
                col.append(result)
                if j and result!=masks[0][i] and changed is None:
                    changed=dict(row=row,values=[typed(typ,0),val],outputs=[masks[0][i],result])
                if outer is not None:
                    expected=reference(outer,Env(dict(row,**{'$':val}),dict(dict(inputs),**{'$':typ})))
                    expected_col.append(expected)
                    if expected!=result and first is None:
                        first=dict(row=row,force=val,actual=result,expected=expected)
            masks.append(col)
            if outer is not None:wants.append(expected_col)
        l1=bool(path)
        l2=l1 and changed is not None
        l3=None if outer is None else (l2 and first is None)
        l4=None if l3 is None else (l3 and not bypass)
        levels=dict(zip(LEVELS,[l1,l2,l3,l4]))
        passed=levels[level]
        why=('OUTER_UNSPECIFIED' if passed is None else 'OK' if passed else
             'NOT_ANCESTOR' if not l1 else 'INEFFECTIVE' if not l2 else
             'WRONG_RESPONSE' if not l3 else 'BYPASS')
        reports.append(dict(point=alias,output=to,level=level,path=path,bypass=bypass,levels=levels,
                            influence=changed,response=masks,expected=wants if outer is not None else None,
                            first_response_error=first,status=why))
        contracts.append(dict(point=alias,output=to,level=level,old=sorted(old),
                              value_id=graph['points'][alias]['id'],
                              outer_id=None if outer is None else digest([inputs,typ,outtypes[to],wants])))
    order=lambda x:(x['point'],x['output'])
    graph['contracts']=sorted(contracts,key=order)
    joint_checks(src,graph,rows)
    graph['contract_id']=digest([VERSION,graph['behavior_id'],graph['contracts'],graph['joint_contracts']])
    graph['reports']=sorted(reports,key=order)
    graph['implementation_id']=digest(graph)
    return graph



def joint_checks(src,graph,rows):
    """Response to an independent intervention on all named points, simultaneous."""
    groups=src.get('joint',[])
    require(type(groups) is list and len(groups)<=8,'JOINT_COUNT','0..8')
    reports=[]; contracts=[]; seen=set()
    types=dict(graph['inputs'])
    kinds={k:t for k,t,_ in graph['cuts']}
    covered={(c['point'],c['output']) for c in graph['contracts']}
    targets={k:t for k,t,_ in graph['outputs']}
    for group in groups:
        require(type(group) is dict and set(group)=={'points','output','outer'},'JOINT_FIELDS','points/output/outer')
        keys=group['points']; to=name(group['output'])
        require(type(keys) is list and len(keys)>=2 and all(type(k) is str and (k,to) in covered for k in keys),
                'JOINT_MEMBERS',to)
        require(len(set(keys))==len(keys),'JOINT_DUPLICATE',keys)
        keys=sorted(keys)
        tag=(to,tuple(keys))
        require(tag not in seen,'JOINT_DUPLICATE',to)
        seen.add(tag)
        require(sum(WIDTH[kinds[k]] for k in keys)<=5,'JOINT_TOO_WIDE',keys)
        kinds_ext={**types,**{'$'+k:kinds[k] for k in keys}}
        probe=Net()
        scope={k:(t,[probe.node('IN',k,i) for i in range(WIDTH[t])]) for k,t in kinds_ext.items()}
        outer=group['outer']
        require(outer is not None,'OUTER_UNSPECIFIED',keys)
        require(probe.expr(outer,scope)[0]==targets[to],'JOINT_OUTER_TYPE',to)
        checks=[]; table=[]; first=None
        for force in all_rows([[k,kinds[k]] for k in keys]):
            expected=[]; actual=[]
            for row in rows:
                intended=reference(outer,Env({**row,**{'$'+k:x for k,x in force.items()}},kinds_ext))
                value=_execute(graph,row,force)['outputs'][to]
                expected.append(intended); actual.append(value)
                if first is None and value!=intended:
                    first=dict(row=row,force=force,actual=value,expected=intended)
            table.append(expected)
            checks.append(dict(force=force,expected=expected,actual=actual))
        reports.append(dict(output=to,points=keys,checks=checks,first=first,
                            status='OK' if first is None else 'JOINT_RESPONSE'))
        contracts.append(dict(output=to,points=keys,outer_id=digest([kinds_ext,targets[to],keys,table])))
    graph['joint_reports']=sorted(reports,key=lambda r:(r['output'],r['points']))
    graph['joint_contracts']=sorted(contracts,key=lambda r:(r['output'],r['points']))


def intervene(plan,values,force):
    """Explicit diagnostic interface. Not used by ordinary runtime execution."""
    bind(plan)
    checked=loads(plan.seal)
    require(type(values) is dict and set(values)==set(dict(checked['inputs'])),'ARGUMENTS','wrong roles')
    for k,t in checked['inputs']:checkval(t,values[k],k)
    allowed={k:t for k,t,_ in checked['cuts']}
    require(type(force) is dict and set(force)<=set(allowed),'FORCE_PORT',list(allowed))
    for k,v in force.items():checkval(allowed[k],v,k)
    return _execute(checked,values,force)


def execute(plan,inputs,force=None):
    return run(plan,inputs) if force is None else intervene(plan,inputs,force)


def shared_dependencies(graph):
    uses=Counter()
    for _,_,registers in graph['outputs']:
        pending=list(registers); seen=set()
        while pending:
            r=pending.pop()
            if r in seen:continue
            seen.add(r)
            node=graph['nodes'][r]
            if node[0]=='N':uses[r]+=1
            pending.extend(parents(node))
    return sum(n>1 for n in uses.values())

def diagnose(source):
    graph=build(source)
    return {k:graph[k] for k in ('version','functions','points','reports','joint_reports','cost','output_shared_gates','behavior_id','contract_id')}


def compile_program(source):
    graph=build(source)
    for r in graph['reports']:
        if r['status']!='OK':
            raise Reject(r['status'],dict(point=r['point'],output=r['output'],path=r['path'],
                                          bypass=r['bypass'],counterexample=r['first_response_error']))
    for r in graph['joint_reports']:
        if r['status']!='OK':raise Reject('JOINT_RESPONSE',r['first'])
    return Compiled(graph,_COMPILER)


def restore(source,plan):
    """Never accept a plan by self-consistency alone."""
    rebuilt=compile_program(source)
    require(type(plan) is dict or isinstance(plan,Compiled),'PLAN_TYPE','object')
    for k,v in rebuilt.items():
        require(k in plan and enc(plan[k])==enc(v),'PLAN_FIELD',k)
    require(enc(plan)==enc(rebuilt),'EXTRA_PLAN_FIELDS',sorted(set(plan)-set(rebuilt)))
    return rebuilt


def port_identity(plan):
    return [plan['behavior_id'],plan['contract_id'],plan['implementation_id']]


def archive(source,format_version):
    plan=compile_program(source)
    require(type(format_version) is int and format_version in (1,2),'ARCHIVE_VERSION',format_version)
    if format_version==1:return dict(schema=1,source=source,program=plan)
    return dict(schema=2,source=source,program=plan,keys=port_identity(plan),
                output_order=[r[0] for r in plan['outputs']],bindings=plan['inputs'])


def migrate(trusted_source,record,to):
    require(type(record) is dict,'ARCHIVE_TYPE','object')
    expected=archive(trusted_source,record.get('schema'))
    require(enc(expected)==enc(record),'ARCHIVE_MISMATCH','source, graph, version or binding')
    return archive(trusted_source,to)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('command',choices=['check','compile','run','trace','probe','truth','replay','archive','migrate'])
    p.add_argument('file')
    p.add_argument('--force',help='JSON cut names and typed values for probe')
    p.add_argument('--data',help='input JSON object, defaults to exhaustive truth table')
    p.add_argument('--saved',help='independently stored plan or archive')
    p.add_argument('--to',type=int,choices=[1,2],default=2)
    args=p.parse_args()
    raw=Path(args.file).read_bytes() if args.file!='-' else sys.stdin.buffer.read()
    require(len(raw)<=131072,'FILE_LIMIT','128 KiB')
    src=loads(raw)
    if args.command=='check':
        ans=diagnose(src)
        errors=[r['status'] for r in ans['reports']+ans['joint_reports'] if r['status']!='OK']
        if errors:
            print(enc(ans))
            return 2 if all(x=='OUTER_UNSPECIFIED' for x in errors) else 3
    elif args.command=='archive':ans=archive(src,args.to)
    elif args.command=='migrate':
        require(bool(args.saved),'SAVED','existing envelope required')
        ans=migrate(src,loads(Path(args.saved).read_bytes()),args.to)
    else:
        if args.command=='replay':
            require(bool(args.saved),'SAVED','existing plan required')
            plan=restore(src,loads(Path(args.saved).read_bytes()))
        else:plan=compile_program(src)
        if args.command=='compile':ans=plan
        elif args.command=='probe':
            require(args.data is not None and args.force is not None,'INPUT','--data and --force required')
            ans=intervene(plan,loads(args.data),loads(args.force))
        elif args.command in ('run','trace'):
            require(args.data is not None,'INPUT','--data required')
            ans=run(plan,loads(args.data))
            if args.command=='run':ans=ans['outputs']
        else:
            invoke=bind(plan)
            ans=[{'inputs':row,**invoke(row)} for row in all_rows(plan['inputs'])]
    sys.stdout.buffer.write((enc(ans)+'\n').encode('utf8'))
    return 0


if __name__=='__main__':
    try:sys.exit(main())
    except (ValueError,OSError,RecursionError,OverflowError) as exc:
        code=exc.code if isinstance(exc,Reject) else 'INPUT'
        sys.stderr.buffer.write((enc(dict(code=code,detail=exc.detail if isinstance(exc,Reject) else str(exc)))+'\n').encode())
        sys.exit(2 if code=='OUTER_UNSPECIFIED' else 3 if code in ('NOT_ANCESTOR','INEFFECTIVE','WRONG_RESPONSE','BYPASS','JOINT_RESPONSE') else 1)
