"""唯向 0.1. One canonical DAG per (input count, truth ID)."""
from functools import lru_cache
from pathlib import Path
import struct,sys
from array import array
from dataclasses import dataclass
import syntax
from depth5 import Depth,ROOT,bits,F

def require(ok,why):
    if not ok:raise ValueError(why)

def ident(n,t):
    require(type(n) is int and 1<=n<=5,'输入数限 1 至 5')
    require(type(t) is int and 0<=t<1<<(1<<n),'编号超出当前输入范围')

@lru_cache(maxsize=5)
def inputs(n):
    ident(n,0)
    return tuple(sum(1<<i for i in range(1<<n) if i>>j&1)for j in range(n))

@lru_cache(maxsize=4)
def table(n):
    b=(ROOT/f'canon{n}.bin').read_bytes()
    require(len(b)==7*(1<<(1<<n)),'规则表长度异常')
    return tuple(struct.iter_unpack('<BHHH',b))

@lru_cache(maxsize=1)
def five():return Depth()
def depth(n,t):
    ident(n,t)
    return five()(t) if n==5 else table(n)[t][0]

@lru_cache(maxsize=1)
def index5():
    z=(ROOT/'index5.bin').read_bytes()
    k=1055456;step=k//8
    require(len(z)==k*8,'五元父点索引损坏')
    ids=array('I',z[:4*k])
    if sys.byteorder!='little':ids.byteswap()
    cols=[int.from_bytes(z[i:i+step],'little')for i in range(k*4,k*8,step)]
    return ids,cols

def ordered_subsets(t):
    i=0
    while True:
        yield i
        if i==t:return
        i=(i-t)&t

def find5(t,d):
    base=F^t
    if d<=5:
        ids,cols=index5()
        mask=(1<<[5,20,166,5742,1055456][d-1])-1
        for j in bits(base):mask&=cols[j]
        # Earlier parents rank first by depth, Hamming weight, then ID.
        rest=mask
        while rest:
            head=rest&-rest;rest^=head;a=ids[head.bit_length()-1];allowed=mask
            for j in bits(a&t):
                allowed&=~cols[j]
                if not allowed:break
            if allowed:
                b=ids[(allowed&-allowed).bit_length()-1]
                return min(a,b),max(a,b)
    else:
        D=five()
        def test(x,y):
            a=base|x;b=base|y
            if D(a)<d and D(b)<d:return (min(a,b),max(a,b))
        if D(base)<d:return base,base
        # Fixed sequence, no system randomness. Each step tries two disjoint masks.
        z=t^0x9e3779b9
        def step(z):
            z^=(z<<13)&F;z^=z>>17
            return z^((z<<5)&F)
        for i in range(4096):
            z=step(z);x=z&t
            pair=test(x,t^x)
            if pair:return pair
            z=step(z);y=z&(t^x)
            pair=test(x,y)
            if pair:return pair
        # Exhaustive fallback. Every valid pair has exactly this form.
        for x in ordered_subsets(t):
            a=base|x
            if D(a)>=d:continue
            for y in ordered_subsets(t^x):
                if D(base|y)<d:return min(a,base|y),max(a,base|y)
    raise ValueError('未能复原父对，请检查数据文件')

@lru_cache(maxsize=100000)
def parent(n,t):
    h=depth(n,t)
    if h==0:
        require(t in inputs(n),'投影异常')
        return None
    a,b=find5(t,h) if n==5 else table(n)[t][2:]
    require(a<=b and ((1<<(1<<n))-1)^(a&b)==t and max(depth(n,a),depth(n,b))+1==h,'父对未通过逐层验证')
    return a,b

def graph(n,t):
    ident(n,t)
    order={}
    def visit(v):
        if v in order:return
        p=parent(n,v)
        if p:
            visit(p[0]);visit(p[1]);order[v]=p
    visit(t)
    return order

def synth(n,t):
    names=dict(zip(inputs(n),syntax._INPUTS))
    lines=['inputs '+' '.join(names.values())]
    for i,(v,(a,b)) in enumerate(graph(n,t).items(),1):
        names[v]='g'+str(i)
        lines.append(f'let g{i} = nand({names[a]}, {names[b]})')
    return '\n'.join(lines+['emit '+names[t]])+'\n'

@dataclass(frozen=True)
class Program:
    n:int
    target:int
    nodes:tuple
    def run(self,word):
        require(type(word) is str and len(word)==self.n and set(word)<=set('01'),'按声明顺序输入等长的 0 或 1')
        values=dict(zip(inputs(self.n),map(int,word)))
        for t,a,b in self.nodes:values[t]=1-(values[a]&values[b])
        return values[self.target]
    @property
    def normalized(self):return synth(self.n,self.target)
    @property
    def truth(self):return ''.join(str(self.run(word))for word in rows(self.n))

def rows(n):
    return [format(i,'0%db'%n)[::-1]for i in range(1<<n)]

def compile_text(text):
    n,items,out=syntax.parse(text)
    env=dict(zip(syntax._INPUTS,inputs(n)))
    names={x:s for s,x in env.items()}
    full=(1<<(1<<n))-1
    for name,left,right,line in items:
        x,y=env[left],env[right];v=full^(x&y)
        prefix=f'第 {line} 行 · {name} → {v} 号　'
        require(x<=y,prefix+f'方向相反。请写 nand({right}, {left})')
        h=1+max(depth(n,x),depth(n,y))
        require(depth(n,v)==h,prefix+f'绕路。当前第 {h} 层，最浅第 {depth(n,v)} 层')
        p=parent(n,v)
        require((x,y)==p,prefix+f'同深但父对未选中。唯一允许的父对为 {p}')
        if v in names:raise ValueError(prefix+f'重复构造。请复用 {names[v]}')
        env[name]=v;names[v]=name
    target=env[out]
    dag=graph(n,target)
    require(set(dag)==set(env.values())-set(inputs(n)),'依赖不完整')
    return Program(n,target,tuple((v,a,b)for v,(a,b) in dag.items()))
