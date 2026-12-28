"""Q37d/1. Closed exact terms. Standard input contains one JSON array per line."""
import hashlib
import json
import re
import sys
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import zip_longest
from math import comb

VERSION = "Q37d/1"
UNITS = {"1": ("ratio", 1), "s": ("time", 1), "m": ("length", 1),
         "cm": ("length", F(1,100)), "m/s": ("speed", 1), "cm/s": ("speed", F(1,100))}
AREA = {"1": "s", "m/s": "m", "cm/s": "cm"}
ROLES = {
    "z": ("literal",), "z4": ("literal",), "q": ("unit","value"),
    "t": ("origin","reading"), "poly": ("unit","origin","domain","ascending"),
    "rational": ("integer",), "lift": ("scalar","origin","domain"),
    "origin": ("source","target_origin"), "unit": ("source","target_unit"),
    "integral": ("integrand","start","stop"),
    **{k: ("left","right") for k in ("add","checked","wrap","eq","trace")}
}

class Stop(Exception):
    pass

def check(ok, path, reason, status="REJECT"):
    if not ok:
        raise Stop(status, path, reason)

def budget(ok, path, reason):
    check(ok, path, reason, "UNKNOWN")

def bounded(x, p):
    budget(max(x.numerator.bit_length(), x.denominator.bit_length()) <= 2048, p, "RESULT_LIMIT")
    return x

# Don't ask Python to convert an arbitrarily long JSON integer to an int.
LONG = object()
def parse_int(token):
    return LONG if len(token.lstrip("-")) > 64 else int(token)

def number(x, p):
    budget(x is not LONG, p, "NUMBER_LIMIT")
    if type(x) is int:
        budget(abs(x) < 10**64, p, "NUMBER_LIMIT")
        return F(x)
    check(type(x) is str and re.fullmatch(r"-?[0-9]+(/[1-9][0-9]*)?", x), p, "EXACT_RATIONAL")
    budget(all(len(v)<=64 for v in x.lstrip("-").split("/")), p, "NUMBER_LIMIT")
    return F(x)

def unit(name, p):
    check(type(name) is str and name in UNITS, p, "UNIT")
    return name

def merged(spans, p):
    out = []
    for a,b in sorted(spans):
        if out and a <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a,b))
    budget(len(out)<=16, p, "SPAN_LIMIT")
    return tuple(out)

def domain(d, p):
    check(type(d) is list and d, p, "DOMAIN")
    budget(len(d)<=16, p, "SPAN_LIMIT")
    spans = []
    for i,row in enumerate(d):
        q = f"{p}/{i}"
        check(type(row) is list and len(row)==2, q, "SPAN")
        a,b = (number(x,f"{q}/{j}") for j,x in enumerate(row))
        check(a<=b, q, "ORDER")
        spans.append((a,b))
    return merged(spans,p)

def trimmed(c):
    while len(c)>1 and c[-1]==0:
        c = c[:-1]
    return tuple(c)

@dataclass(frozen=True)
class Port:
    kind: str
    unit: str = ""
    origin: F | None = None
    domain: tuple = ()
    reading: F | None = None
    bits: int = 0

    def key(self):
        if self.kind == "f":
            return ("f", self.unit, self.origin, self.domain)
        if self.kind == "t":
            return ("t", self.origin, self.reading)
        if self.kind == "q":
            return ("q", self.unit)
        if self.kind == "z":
            return ("z", self.bits)
        return ("decision",)

@dataclass(frozen=True)
class Plan:
    op: str
    port: Port
    children: tuple = ()
    data: tuple = ()

    def key(self):
        return (self.op, self.port.key(), self.data, tuple(child.key() for child in self.children))

    def identity(self):
        # Digest is just an index. The complete typed key defines plan identity.
        return hashlib.sha256(encode((VERSION, self.key())).encode("ascii")).hexdigest()

def compile_tree(tree):
    count = 0
    def visit(e,p,depth):
        nonlocal count
        count += 1
        budget(count<=127 and depth<=48, p, "TREE_LIMIT")
        check(type(e) is list and e and type(e[0]) is str and e[0] in ROLES, p, "OP")
        op = e[0]
        check(len(e)==len(ROLES[op])+1, p, "ARITY")
        def loc(i):
            return f"{p}/{i}"
        def sub(i, kinds):
            child = visit(e[i],loc(i),depth+1)
            check(child.port.kind in kinds,loc(i),"NEED_"+kinds)
            return child
        def literal(i):
            return number(e[i],loc(i))
        if op in ("z","z4"):
            bits = 3 if op=="z" else 4
            n = 1<<(bits-1)
            budget(e[1] is not LONG,loc(1),"NUMBER_LIMIT")
            check(type(e[1]) is int and -n<=e[1]<n,loc(1),f"I{bits}_LITERAL")
            return Plan(op,Port("z",bits=bits),data=(e[1],))
        if op=="q":
            return Plan(op,Port("q",unit(e[1],loc(1))),data=(literal(2),))
        if op=="t":
            return Plan(op,Port("t",origin=literal(1),reading=literal(2)))
        if op=="rational":
            return Plan(op,Port("q","1"),(sub(1,"z"),))
        if op in ("poly","lift"):
            children = (sub(1,"q"),) if op=="lift" else ()
            u = children[0].port.unit if children else unit(e[1],loc(1))
            port = Port("f",u,literal(2),domain(e[3],loc(3)))
            c = ()
            if op=="poly":
                check(type(e[4]) is list and e[4],loc(4),"COEFFS")
                budget(len(e[4])<=16,loc(4),"COEFF_LIMIT")
                c = trimmed(tuple(number(v,f"{p}/4/{i}") for i,v in enumerate(e[4])))
                budget(len(c)<=4,loc(4),"DEGREE")
            return Plan(op,port,children,c)
        if op=="unit":
            x = sub(1,"qf")
            a = x.port
            u = unit(e[2],loc(2))
            check(UNITS[u][0]==UNITS[a.unit][0],loc(2),"DIMENSION")
            return Plan(op,Port(a.kind,u,a.origin,a.domain),(x,))
        if op=="origin":
            x = sub(1,"tf")
            a = x.port
            o = literal(2)
            d = o-a.origin
            if a.kind=="t":
                port = Port("t",origin=o,reading=bounded(a.reading-d,p))
            else:
                spans = tuple((bounded(l-d,p),bounded(r-d,p)) for l,r in a.domain)
                port = Port("f",a.unit,o,spans)
            return Plan(op,port,(x,))
        if op=="integral":
            x = sub(1,"f")
            a = x.port
            budget(a.unit in AREA,loc(1),"INTEGRAL_UNIT")
            ends = []
            for i in (2,3):
                end = sub(i,"t")
                check(end.port.origin==a.origin,loc(i),"ORIGIN")
                check(any(l<=end.port.reading<=r for l,r in a.domain),loc(i),"OUTSIDE")
                ends.append(end)
            lo,hi = sorted(t.port.reading for t in ends)
            check(any(l<=lo and hi<=r for l,r in a.domain),p,"GAP")
            return Plan(op,Port("q",AREA[a.unit]),(x,*ends))
        is_cmp = op in ("eq","trace")
        check(not is_cmp or depth==0,p,"ROOT_DECISION")
        x = sub(1,"zqft" if is_cmp else "qf" if op=="add" else "z")
        a = x.port
        y = sub(2,a.kind)
        b = y.port
        check(a.bits==b.bits,loc(2),"WIDTH")
        check(a.unit==b.unit,loc(2),"UNIT_MATCH")
        check(a.origin==b.origin,loc(2),"ORIGIN")
        if is_cmp:
            port = Port("decision")
        elif a.kind=="f":
            spans = merged(((max(l,u),min(r,v)) for l,r in a.domain for u,v in b.domain
                            if max(l,u)<=min(r,v)),p)
            check(spans,p,"EMPTY_INTERSECTION")
            port = Port("f",a.unit,a.origin,spans)
        else:
            port = a
        return Plan(op,port,(x,y))
    return visit(tree,"$",0)

def equivalent(a,x,b,y):
    if a.key()!=b.key():
        return False
    if a.kind=="f" and all(l==r for l,r in a.domain):
        return all(sum(v*t**k for k,v in enumerate(x))==sum(v*t**k for k,v in enumerate(y))
                   for t,_ in a.domain)
    return x==y

def execute(plan, events):
    def visit(n,p):
        op,a = n.op,n.port
        if op in ("z","z4","q"):
            return n.data[0]
        if op=="poly":
            return n.data
        if op=="t":
            return a.reading
        if op in ("eq","trace"):
            left,right = n.children
            x = visit(left,p+"/1")
            split = len(events)
            y = visit(right,p+"/2")
            same = equivalent(left.port,x,right.port,y)
            def relative(rows):
                return [(e["path"][3:],e["op"],e["bits"],e["exact"]) for e in rows]
            return same and (op=="eq" or relative(events[:split])==relative(events[split:]))
        args = [visit(child,f"{p}/{i}") for i,child in enumerate(n.children,1)]
        x = args[0]
        src = n.children[0].port
        if op in ("wrap","checked"):
            s = x+args[1]
            half = 1<<(a.bits-1)
            if not -half<=s<half:
                check(op=="wrap",p,"OVERFLOW","ERROR")
                events.append(dict(path=p,op=op,bits=a.bits,exact=s))
                s = (s+half)%(2*half)-half
            return s
        if op=="rational":
            return F(x)
        if op=="lift":
            return (x,)
        if op=="add":
            if a.kind=="q":
                return bounded(x+args[1],p)
            return trimmed(tuple(bounded(i+j,p) for i,j in zip_longest(x,args[1],fillvalue=F(0))))
        if op=="unit":
            scale = F(UNITS[src.unit][1])/UNITS[a.unit][1]
            if a.kind=="q":
                return bounded(x*scale,p)
            return tuple(bounded(z*scale,p) for z in x)
        if op=="origin":
            if a.kind=="t":
                return a.reading
            d = a.origin-src.origin
            return tuple(bounded(sum(x[j]*comb(j,k)*d**(j-k) for j in range(k,len(x))),p)
                         for k in range(len(x)))
        if op=="integral":
            l,r = args[1:]
            return bounded(sum(c*(r**k-l**k)/k for k,c in enumerate(x,1)),p)
        raise AssertionError(op)

    v = visit(plan,"$")
    port = plan.port
    if port.kind=="decision":
        return dict(status="EQUAL" if v else "DIFFERENT")
    if port.kind=="z":
        value = ["z" if port.bits==3 else "z4",v]
    elif port.kind=="t":
        value = ["t",port.origin,v]
    else:
        value = [*port.key(),v]
    return dict(status="VALUE",value=value)

def encode(obj):
    return json.dumps(obj,default=str,ensure_ascii=True,separators=(",",":"))

def process(tree, build=False):
    stage = "BUILD"
    events = []
    try:
        plan = compile_tree(tree)
        key = plan.identity()
        if build:
            return dict(status="PLAN",version=VERSION,identity=key,root=plan.op,
                        roles=ROLES[plan.op],inputs=[n.port.key() for n in plan.children],
                        output=plan.port.key())
        stage = "RUN"
        return dict(**execute(plan,events),events=events,identity=key)
    except Stop as exc:
        status,path,reason = exc.args
        out = dict(status=status,stage=stage,path=path,reason=reason,events=events)
        if stage=="RUN":
            out["identity"] = key
        return out

def menu(e):
    # Validate each candidate together with its actual continuation.
    if not (type(e) is list and len(e)==4 and e[0]=="integral" and type(e[1]) is list and e[1]):
        return dict(status="REJECT",stage="BUILD",path="$",reason="MENU")
    if len(e[1])>32:
        return dict(status="UNKNOWN",stage="BUILD",path="$/1",reason="MENU_LIMIT")
    rows = [process(["integral",term,e[2],e[3]],True) for term in e[1]]
    return dict(status="MENU",enabled=[i for i,row in enumerate(rows) if row["status"]=="PLAN"],rows=rows)

def line(raw, mode):
    if len(raw)>65536:
        return dict(status="UNKNOWN",stage="READ",path="$",reason="LINE_LIMIT")
    try:
        tree = json.loads(raw,parse_int=parse_int,parse_constant=lambda _: None)
    except RecursionError:
        return dict(status="UNKNOWN",stage="READ",path="$",reason="DEPTH")
    except (UnicodeDecodeError,json.JSONDecodeError):
        return dict(status="REJECT",stage="READ",path="$",reason="JSON")
    return menu(tree) if mode=="--menu" else process(tree,mode=="--build")

if __name__=="__main__":
    if sys.argv[1:] not in ([],["--run"],["--build"],["--menu"]):
        raise SystemExit("domain.py [--run|--build|--menu] < input.jsonl")
    for raw in sys.stdin.buffer:
        print(encode(line(raw.rstrip(b"\r\n"),sys.argv[-1])))
