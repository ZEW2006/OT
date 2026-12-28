"""Independent CLI checks. No import from the implementation, no writes. Python 3.10+."""
import json
import sys
import subprocess
from pathlib import Path
from fractions import Fraction as R
from collections import Counter, defaultdict
from itertools import product

if not __debug__:
    raise SystemExit("Assertions required")
base = Path(__file__).resolve().parents[1]
if sys.argv[1:] not in ([],["--first"]):
    raise SystemExit("verify.py [--first]")
runner = base/("evidence/first.py" if sys.argv[1:] else "domain.py")
def code(x):
    return json.dumps(x,separators=(",",":"),default=str)
def report(name,data):
    print(name,code(data))
def records(path):
    return [json.loads(l) for l in (base/path).read_bytes().splitlines()]
def call(lines, mode="--run", limit=None):
    args = [sys.executable,"-B","-X","utf8"]
    if limit:
        args += ["-X","int_max_str_digits="+str(limit)]
    payload = b"\n".join(lines)+b"\n"
    p = subprocess.run(args+[str(runner),mode],input=payload,capture_output=True)
    assert p.returncode==0 and not p.stderr,(p.returncode,p.stderr[:1000])
    ans = [json.loads(l) for l in p.stdout.splitlines()]
    assert len(ans)==len(lines)
    return ans

def result(value,events=()):
    return dict(status="VALUE",value=value,events=list(events))
def decision(yes,events=()):
    return dict(status="EQUAL" if yes else "DIFFERENT",events=list(events))
def halt(why,path="$",status="REJECT",stage="BUILD",events=()):
    return dict(status=status,reason=why,path=path,stage=stage,events=list(events))
def wrap(path,exact,bits=3):
    return {"path":path,"op":"wrap","exact":exact,"bits":bits}
def old_shape(row):
    out = dict(row)
    out["events"] = [dict(e,bits=3) for e in out["events"]]
    if "reason" in out:
        out["stage"] = "RUN" if out["reason"] in ("OVERFLOW","RESULT_LIMIT") else "BUILD"
    return out
tests = []
def case(name,tree,want):
    line = tree if isinstance(tree,bytes) else code(tree).encode()
    tests.append((name,line,want))
    return len(tests)-1

# The old large-sum example is left-associated. From each unit fraction's
# denominator alone, independently obtain a tight bound on each reduced result.
from math import gcd
historical = records("check/edge.jsonl")
assert len(historical)==13
huge = historical[-1][1][1]
def terms(e):
    if e[0]=="q":
        assert e[1]=="1" and e[2].startswith("1/")
        return [int(e[2][2:])]
    assert e[0]=="add" and e[2][0]=="q"
    return terms(e[1])+terms(e[2])
den = 1
bits = []
divisors = terms(huge)
for d in divisors:
    assert gcd(den,d)==1 and d>len(divisors)
    den *= d
    bits.append(den.bit_length())
# Pairwise coprime, so no factor of a denominator divides the sum numerator.
# All sums strictly between 0 and 1, so the denominator dominates.
at_limit = next(i for i,b in enumerate(bits,1) if b>2048)
where = "/1"*(len(bits)-at_limit)
report("prefix denominators",dict(bits=bits,first=at_limit,standalone="$"+where))
def too_large(root="$"):
    return halt("RESULT_LIMIT",root+where,"UNKNOWN","RUN")

# Preserve raw historical JSON tokens even when this process uses a low digit limit.
scan = json.JSONDecoder(parse_int=lambda _: None)
changes = []
for line in (base/"check/old.jsonl").read_text(encoding="utf8").splitlines():
    _,end = scan.raw_decode(line,1)
    tree = line[1:end]
    want = old_shape(json.loads(line[end+1:-1]))
    if want.get("reason")=="RESULT_LIMIT":
        assert json.loads(tree)==huge
        changes.append([len(tests),want["path"],too_large()["path"]])
        want = too_large()
    case("old5030",tree.encode(),want)
assert len(tests)==5030 and len(changes)==1
report("old paths changed, zero-based",changes)
for name,tree,old in historical:
    want = old_shape(old)
    if name=="same oversized result":
        want = too_large("$/1")
    case("edge13",tree,want)
limit_probe = [code(tree).encode() for name,tree,old in historical] + [
    code(huge).encode(), b'["q","1",1'+b'0'*1100+b']', code(["q","1","1"+"0"*1100]).encode()]
for raw in limit_probe[-3:]:
    case("extra_limits",raw,too_large() if raw==limit_probe[-3]
         else halt("NUMBER_LIMIT","$/2","UNKNOWN"))
case("extra_limits",["trace",huge,huge],too_large("$/1"))
case("extra_limits",["add",huge,["q","1",0]],too_large("$/1"))
case("extra_limits",["q","1","9"*64],result(["q","1","9"*64]))
case("extra_limits",["q","1","1/"+("9"*65)],halt("NUMBER_LIMIT","$/2","UNKNOWN"))

# Full signed 3 and 4 bit tables. Compute bits and carry independently from signed modulo.
for width in (3,4):
    tag = "z" if width==3 else "z4"
    half = 1<<(width-1)
    for x,y in product(range(-half,half),repeat=2):
        carry = acc = 0
        for i in range(width):
            u,v = x>>i&1,y>>i&1
            acc |= (u^v^carry)<<i
            carry = (u&v)|(carry&(u^v))
        z = acc-2*half if acc&half else acc
        ov = (x<0)==(y<0) and (x<0)!=(z<0)
        checked = ["checked",[tag,x],[tag,y]]
        wrapping = ["wrap",[tag,x],[tag,y]]
        case(tag+"_check",checked,halt("OVERFLOW","$","ERROR","RUN") if ov else result([tag,z]))
        case(tag+"_wrap",wrapping,result([tag,z],[wrap("$",x+y,width)] if ov else []))
        def chain(n):
            return ["integral",["lift",["rational",n],0,[[-1,2]]],["t",0,"-1/2"],["t",0,1]]
        for obs in ("eq","trace"):
            ev = [wrap("$/1/1/1/1",x+y,width)] if ov else []
            case(tag+"_"+obs,[obs,chain(wrapping),chain([tag,z])],decision(not ov or obs=="eq",ev))

# Different clocks, moving units, holes, singletons and touching spans. Test a whole
# candidate menu each time. Oracle probes cells in global time, never merges domains.
def q(u,x):
    return ["q",u,str(x)]
def poly(u,o,d,c):
    return ["poly",u,str(o),d,list(map(str,c))]
def at(o,x):
    return ["t",str(o),str(x)]
def candidate(f,l,r):
    return ["integral",f,at(0,l),at(0,r)]
def contains(d,t):
    return any(a<=t<=b for a,b in d)
def horner(c,t):
    y = R(0)
    for x in reversed(c):
        y = y*t+x
    return y
D = [[[-2,2]],[[-2,-1],[0,2]],[[-2,-2],[1,1]],[[-2,0],[0,2]]]
clock = list(map(R,("-1","0","1/2")))
points = list(map(R,("-2","-1","-1/2","0","1/2","1","2")))
C = (R(1),R(2),R(-1),R(3,4))
K = (R(-2),R(1),R(1,2))
A = ["add",q("m/s","1/2"),["unit",q("cm/s",250),"m/s"]]
menus = []
for domain,o,h,l,r in product(D,clock,clock,points,points):
    def both(t):
        return contains(domain,t-o) and -2<=t-h<=2
    cuts = sorted({a+o for span in domain for a in span}|{h-2,h+2,l,r})
    def speed(t):
        return horner(C,t-o)/100+horner(K,t-h)
    x = ["unit",["origin",poly("cm/s",o,domain,C),0],"m/s"]
    y = ["origin",poly("m/s",h,[[-2,2]],K),0]
    terms = [A,["lift",A,0,[[-2,2]]],["add",x,y],
             poly("m/s",1,[[-3,3]],[0]),poly("m",0,[[-2,2]],[0])]
    if not any(both(t) for t in cuts):
        want = halt("EMPTY_INTERSECTION","$/1")
    elif not both(l) or not both(r):
        want = halt("OUTSIDE","$/3" if both(l) else "$/2")
    elif any(not both((a+b)/2) for a,b in zip(cuts,cuts[1:]) if min(l,r)<=a<b<=max(l,r)):
        want = halt("GAP")
    else:
        area = (r-l)*(speed(l)+4*speed((r+l)/2)+speed(r))/6
        want = result(q("m",area))
    expected = [halt("NEED_f","$/1"),result(q("m",3*(r-l))),want,
                halt("ORIGIN","$/2"),halt("INTEGRAL_UNIT","$/1","UNKNOWN")]
    ids = [case("menu_"+label,candidate(f,l,r),v) for label,f,v in
           zip(("scalar","lift","cubic","clock","unit"),terms,expected)]
    menus.append((code(candidate(terms,l,r)).encode(),ids))

# Explicit changes to a continuation or an operand. No inference from final values.
w = ["wrap",["z",3],["z",1]]
e = ["checked",["z",3],["z",1]]
zero = ["z",0]
unit_grid = []
for a,b in product((-1,0,1),(-100,0,100)):
    for converted in (False,True):
        right = q("cm",b)
        if converted:
            right = ["unit",right,"m"]
        tree = ["eq",q("m",a),right]
        unit_grid.append(case("units18",tree,decision(a*100==b) if converted else halt("UNIT_MATCH","$/2")))
manual = []
def example(label,tree,want):
    manual.append((label,case("manual",tree,want)))
example("clock values",["eq",at(1,2),at(1,1)],decision(False))
example("clock mismatch",["eq",at(1,2),at(0,3)],halt("ORIGIN","$/2"))
example("shift",["eq",["origin",at(1,2),0],at(0,3)],decision(True))
example("shift unequal",["eq",["origin",at(1,2),0],at(0,4)],decision(False))
example("width",["eq",["z4",1],["z",1]],halt("WIDTH","$/2"))
example("width conversion",["eq",["rational",["z4",1]],["rational",["z",1]]],decision(True))
example("implicit strategy",["add",zero,zero],halt("NEED_qf","$/1"))
example("checked vs wrap",["trace",["checked",zero,zero],["wrap",zero,zero]],decision(True))
example("checked error",["trace",w,e],halt("OVERFLOW","$/2","ERROR","RUN",[wrap("$/1",4)]))
example("trace identical",["trace",w,w],decision(True,[wrap("$/1",4),wrap("$/2",4)]))
example("trace vs plain",["trace",w,["z",-4]],decision(False,[wrap("$/1",4)]))
example("event path",["trace",["wrap",zero,w],["wrap",w,zero]],decision(False,
        [wrap("$/1/2",4),wrap("$/2/1",4)]))
example("build first",["eq",e,q("1",4)],halt("NEED_z","$/2"))
example("same error",["eq",e,e],halt("OVERFLOW","$/1","ERROR","RUN"))
example("gap even after cancellation",candidate(["add",poly("m/s",0,[[0,1],[2,3]],[1]),
        poly("m/s",0,[[0,3]],[-1])],3,0),halt("GAP"))
example("touching",candidate(poly("m/s",0,[[1,3],[0,1]],[1]),3,0),result(q("m",-3)))
example("duration",["integral",poly("m/s",0,[[0,2]],[0]),q("s",1),at(0,1)],halt("NEED_t","$/2"))
example("constant via lift",["eq",["lift",A,0,[[0,3]]],poly("m/s",0,[[0,3]],[3])],decision(True))
example("domain mismatch",["eq",poly("m/s",0,[[0,3]],[0]),poly("m/s",0,[[0,2]],[0])],decision(False))
example("isolated",["eq",poly("1",0,[[0,0],[1,1]],[0,-1,1]),poly("1",0,[[0,0],[1,1]],[0])],decision(True))
example("mixed",["eq",poly("1",0,[[0,0],[1,2]],[0,-1,1]),poly("1",0,[[0,0],[1,2]],[0])],decision(False))
example("too many spans",poly("1",0,[[i,i] for i in range(17)],[0]),halt("SPAN_LIMIT","$/3","UNKNOWN"))
example("unknown degree",poly("1",0,[[0,2]],[0,0,0,0,1]),halt("DEGREE","$/4","UNKNOWN"))
example("bad op",["eval",0],halt("OP"))
example("forged plan",{"status":"PLAN","identity":"forged"},halt("OP"))
example("bad arity",["q",5],halt("ARITY"))
example("boolean",["z4",True],halt("I4_LITERAL","$/1"))
example("zero alias",["eq",q("m",0),q("s",0)],halt("UNIT_MATCH","$/2"))

public = records("samples.jsonl")
public_want = [halt("NEED_f","$/1"),result(q("m",15)),result(q("m",3)),halt("GAP"),
               halt("OVERFLOW","$/1/1/1","ERROR","RUN"),decision(True,[wrap("$/1",4)]),
               decision(False,[wrap("$/1",4)]),halt("INTEGRAL_UNIT","$/1","UNKNOWN")]
assert len(public)==len(public_want)
for term,want in zip(public,public_want):
    case("public",term,want)
pubmenu, = records("menus.jsonl")
pubmenu_want = [public_want[0],public_want[1],public_want[1],halt("ORIGIN","$/2"),halt("GAP"),
                public_want[4],public_want[7]]
assert len(pubmenu[1])==len(pubmenu_want)
pubids = [case("publicmenu",[pubmenu[0],f,*pubmenu[2:]],v) for f,v in zip(pubmenu[1],pubmenu_want)]
menus.append((code(pubmenu).encode(),pubids))

lines = [line for _,line,_ in tests]
results = call(lines)
builds = call(lines,"--build")
counts = defaultdict(Counter)
issues = []
for i, ((group,raw,want),got,built) in enumerate(zip(tests,results,builds)):
    counts[group][got["status"]] += 1
    viable = want.get("stage")!="BUILD"
    if viable:
        ok = (built.get("status")=="PLAN" and len(built["identity"])==64
              and got.get("identity")==built["identity"]
              and {k:v for k,v in got.items() if k!="identity"}==want)
    else:
        ok = built==got==want
    if not ok:
        issues.append((i,group,raw.decode(),want,got,built))
report("groups",counts)
report("all",dict(n=len(tests),build=Counter(d["status"] for d in builds),
                  run=Counter(d["status"] for d in results),mismatch=len(issues)))
for row in issues[:3]:
    report("mismatch",row)
assert not issues
for i,(label,expr,old) in enumerate(historical,5030):
    report("edge13",[label,old["status"],results[i]])
for i in unit_grid:
    report("unit",[json.loads(tests[i][1]),results[i]["status"]])
for label,i in manual:
    report("manual",[label,json.loads(tests[i][1]),results[i]])

# Direct construction, menu validation and independent acceptance must agree.
reports = call([line for line,ids in menus],"--menu")
fp = fn = unknown = enabled = count = 0
for row,(_,ids) in zip(reports,menus):
    capable = [j for j,k in enumerate(ids) if tests[k][2].get("stage")!="BUILD"]
    fp += len(set(row["enabled"])-set(capable))
    fn += len(set(capable)-set(row["enabled"]))
    assert row["status"]=="MENU" and row["rows"]==[builds[k] for k in ids]
    unknown += sum(b["status"]=="UNKNOWN" for b in row["rows"])
    enabled += len(row["enabled"])
    count += len(ids)
assert fp==fn==0 and reports[-1]["enabled"]==[1,2,5]
report("menus",dict(n=len(menus),candidates=count,enabled=enabled,unknown=unknown,blocked=count-enabled-unknown,
                    false_allow=fp,false_reject=fn,build_delta=0))
assert builds[pubids[1]]["identity"]!=builds[pubids[2]]["identity"]
assert builds[pubids[1]]["inputs"]==builds[pubids[2]]["inputs"]
key_probes = [poly("m/s",0,[[0,2]],[1]),poly("m/s",0,[[0,1],[1,2]],["2/2",0]),
              poly("m/s",1,[[0,2]],[1]),poly("cm/s",0,[[0,2]],[1]),poly("m/s",0,[[0,1]],[1]),
              ["checked",zero,zero],["wrap",zero,zero],["z4",0],zero]
keys = [row["identity"] for row in call([code(t).encode() for t in key_probes],"--build")]
assert keys[0]==keys[1] and len(set(keys))==8
report("typed identities",keys)
configs = (640,4300) if hasattr(sys,"get_int_max_str_digits") else (None,None)
low,high = [call(limit_probe,limit=x) for x in configs]
assert low==high==results[5030:5046]
report("digit thresholds",dict(configs=configs,n=len(low),delta=0,last=low[-3:]))

# Strict UTF-8 JSON. NaN and infinities are not JSON numbers.
bad = [b'["q","m",NaN]',b'["q","m",Infinity]',b'["q","m",-Infinity]',
       b'[',b'["q","m",1]'.decode().encode("utf-16"),b'\xff']
observed = call(bad)
report("bad input",observed)
assert observed==[dict(status="REJECT",stage="READ",path="$",reason="JSON")]*len(bad)
print("PASS")
