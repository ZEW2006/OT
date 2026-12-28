"""Run with python -B -X utf8 verify_history.py in any integrated handoff. Reads data only."""
from pathlib import Path
import csv,json,hashlib,collections,itertools,sys,re
R=Path(__file__).resolve().parent
P=R/'chronicle';H=R/'history';S=R/'evidence'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rd(p):return p.read_text(encoding='utf-8-sig')
def get(p):return json.loads(rd(p))
def rows(p):
 with p.open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f))
def audit():
 hashes=get(P/'SHA256.json')
 assert len(hashes)==80 and all(sha(P/k)==v for k,v in hashes.items())
 ix=rows(P/'INDEX.csv')
 assert len(ix)==79 and all((P/x['相对路径']).stat().st_size==int(x['字节数']) and x['SHA256']==hashes[x['相对路径']] for x in ix)
 assert len(re.findall(r'^> ',rd(P/'Conversation-Excerpts.md'),re.M))==50
 quotes=re.findall(r'^> (.+)$',rd(P/'Conversation-Excerpts.md'),re.M)
 main=[(i,s[2:])for i,s in enumerate(rd(P/'Weixiang-Chronicle.md').splitlines(),1)if s.startswith('> ')]
 assert len(main)==26 and [i for i,s in main if not any(s in q for q in quotes)]==[271]
 assert len(list((P/'01-origins').glob('*.md')))==4
 index=rows(R/'Archive81.csv');assert len(index)==81
 for t in index:
  assert sha(P/t['纪事内路径'])==t['SHA256']
  if t['既有对照']:assert sha(R/t['既有对照'])==t['SHA256']
 assert sum(bool(t['既有对照'])for t in index)==40
 print('PASS 81 archive files, 40 byte matches, 50 quotations')
 a=rows(R/'Agenda.csv');old=rows(S/'baseline-agenda.csv');new=rows(P/'tables/Agenda38.csv')
 raw=re.findall(r'^\*\*(\d\d)　(.+?)\*\*　(\S+)\s*\n([^\n]+)',rd(H/'R22/original/notes/Weixiang-Agenda.md'),re.M)
 s22=rows(H/'Review/agenda.csv');s23=rows(H/'R23/Weixiang-Agenda-R23.csv');s24=rows(H/'R24/Weixiang-Agenda-R24.csv')
 assert len(raw)==len(a)==len(new)==len(old)==len(s22)==len(s23)==len(s24)==38
 assert len(old[0])==17
 for i,(f,g,o,(n,q,p,b))in enumerate(zip(a,new,old,raw,strict=True)):
  assert all(f[k]==g[k]==v for k,v in o.items())
  assert (f['编号'],f['原题'],f['原优先级'],f['原说明'])==('Q'+n,q,p,b)
  assert f['第22轮状态']==s22[i]['本次状态'] and f['第23轮状态']==s23[i]['第23轮状态'] and f['第24轮状态']==s24[i]['第24轮状态']==f['状态']
  assert f['复核']!=f['主责']
  assert all((R/name).exists() for name in f['增补依据'].split('；'))
 assert collections.Counter(r['原优先级'] for r in a)=={'先做':5,'随后':25,'探索':8}
 assert {r['编号'] for r in a if r['安排']=='首批'}=={'Q04','Q05','Q27','Q31'}
 assert sha(R/'Candidates.csv')==sha(P/'tables/Candidates31.csv')
 print('PASS 38 x 17 existing fields, original texts, priorities and states for 3 rounds')
def labs():
 mistakes=corrected=total=0
 for s,b,c,t in itertools.product(range(10),repeat=4):
  if b>c:continue
  total+=1
  real=s<=b<=c<=t
  mistakes+=int(s<=max(b,c)<=t and not real)
  corrected+=int(((s<=b)and(c<=t))!=real)
 assert (total,mistakes,corrected)==(5500,495,0)
 joint=get(S/'audit.json')
 assert [(joint[k]['feasible'],joint[k]['forced']) for k in ['T0','T14']]==[(2633,88),(2594,92)]
 assert joint['different_definitions_between_teams']==dict(T0=104,T14=109)
 print('PASS chain 5500/495/0, joint archive T14=2594/92 and 109')
def graph(n):
 mask=(1<<(1<<n))-1
 depth={sum(1<<i for i in range(1<<n)if i>>j&1):0 for j in range(n)}
 parents=collections.defaultdict(list)
 for d in range(1,20):
  for a,b in itertools.combinations_with_replacement(sorted(depth),2):
   if 1+max(depth[a],depth[b])!=d:continue
   t=mask^(a&b)
   if depth.setdefault(t,d)==d:parents[t].append((a,b))
  if len(depth)==mask+1:break
 assert len(depth)==mask+1
 partners=collections.defaultdict(set);targets=collections.defaultdict(set);essential=collections.Counter()
 for t,opts in parents.items():
  essential.update(set.intersection(*(set(pair)for pair in opts)))
  for a,b in opts:
   for x,y in [(a,b),(b,a)]:partners[x].add(y);targets[x].add(t)
 xyz={x:(len(partners[x]),len(targets[x]),essential[x])for x in depth}
 xbk={t:(len(partners[t]),len(opts),sum(len(partners[a]&partners[b])for a,b in opts)) for t,opts in parents.items()}
 return depth,parents,partners,xyz,xbk
def evidence():
 d2,ps2,_,xyz2,k2=graph(2)
 assert k2[0]==k2[8]==(0,1,4) and xyz2[7]==(4,4,2) and xyz2[15]==(4,4,1)
 d,p,M,xyz,k=graph(3)
 assert len(p)==253 and sum(map(len,p.values()))==3269
 assert (len(set(xyz.values())),len({xyz[t]for t in p}),len(set(k.values())))==(46,45,79)
 assert {xyz[t]for t in [170,204,240]}=={(30,13,6)}
 assert xyz[119]==(61,38,15)and xyz[255]==(77,77,1)
 assert M[10]&M[34]==M[42] and len(M[42])==11
 assert {255^(t&m)for t in (10,34,42)for m in M[42]}=={253}
 assert all(107 in M[t]for t in [57,75,121]) and [255^(t&107) for t in (57,75,121)]==[214,180,150]
 print('PASS XYZ 46 all / 45 derived, XBK 79, NAND with 107 returns 214,180,150')
 def cost(T):
  A={x:set() for x in d if not d[x]}
  for t in sorted(p,key=d.get):
   a,b=T[t];assert (a,b)in p[t]
   A[t]={a,b}|A[a]|A[b]
  return sum(map(len,A.values())),sum(len(set(x))for x in T.values()),{t:len(A[t]) for t in p}
 base={int(x['t']):(int(x['a']),int(x['b']))for x in rows(P/'tables/base.csv')}
 assert cost(base)[:2]==(1856,435)
 tbl=get(H/'R22/original/paper/data.json')['tables']
 tests=get(P/'tables/rescues.json')
 assert len(tests)==19
 coverage=collections.Counter()
 for t in tests:
  i,y,pair=t['origin'];T={int(a):tuple(q)for a,q in tbl[i].items()};T[y]=tuple(pair)
  C,E,A=cost(T);assert (C,E)==(1856,435)
  w,=t['witnesses'];coverage[tuple(x[0] for x in w['edits'])]+=1
  for key in itertools.product([0,1],repeat=3):
   U=T.copy()
   for bit,(a,v0,v1) in zip(key,w['edits']):
    assert list(T[a])==v0;U[a]=tuple(v1 if bit else v0)
   code=''.join(map(str,key));c,e,s=cost(U)
   assert e==435 and c-C==int(code in ('011','101'))
   assert [c-C,sorted(t for t in A if s[t]!=A[t])]==w['outcomes'][code]
 assert sorted(coverage.values())==[1,18]
 assert coverage=={(79,115,188):18,(59,93,230):1}
 good={0,1,2,4,6,7}
 for bad in (3,5):
  assert all(any((v&mask)==(bad&mask) for v in good)for mask in (3,5,6))
  assert any(((a&b)|(b&c)|(a&c))==bad for a,b,c in itertools.combinations(good,3))
 models=[(3,3,1),(1,1,2),(2,2,2)]
 assert {v for v in range(8) if any(all(row[j]&(1<<(v>>(2-j)&1)) for j in range(3)) for row in models)}==good
 print('PASS 3-bit projections, majority obstruction, ternary auxiliary')
 count=get(H/'R22/bounds/count.json')
 assert count['count']==6*count['input_orbits']==324*count['without_four_free']==12435566174516456471248733705601024
 print('PASS 19 x 8 tables, 011 and 101 only. Saved counts agree with factors 6 and 324')
 alt=set()
 for t in sorted(d,key=d.get):
  for a,b in p.get(t,[]):
   alt.add((t,a));alt.add((t,b));alt.update((t,v) for u,v in list(alt) if u in (a,b))
 chains=rows(P/'tables/chains3.csv')
 assert len(chains)==300 and len({x['H'] for x in chains})==114
 g=collections.Counter()
 for x in chains:
  h,f=int(x['H']),int(x['F_lifted'])
  assert int((h,f)in alt)==int(x['F_possible_in_some_pointwise_shallowest_graph'])
  g['original' if int(x['F_visible']) else 'other' if (h,f)in alt else 'depth' if d[f]>=d[h] else 'blocked']+=1
 assert g==dict(original=65,other=106,depth=57,blocked=72)
 print('PASS 300 chains',dict(g))
def state():
 records=get(H/'R24/state/results.json')['circuits']['withdraw']['sequences']
 outcomes=collections.Counter();cases=set()
 def debit(s,q):return (s-q,1) if q<=s else (s,0)
 for r in records:
  s,a,b=r['args'];cases.add((s,a,b))
  x=debit(s,a);y=debit(x[0],b);bad=debit(s,b)
  assert [x,y]==[(r['new0']+2*r['new1'],r['success']) for r in r['steps']]
  outcomes[(y[0]!=bad[0],y[1]!=bad[1])]+=1
 assert len(cases)==len(records)==64 and outcomes=={(False,False):40,(True,False):14,(False,True):4,(True,True):6}
 print('PASS 64 old-state replays, 24 differences, 10 detected by success, 14 missed')
if __name__=='__main__':
 if not __debug__:raise SystemExit('Please keep assertions enabled')
 audit();labs();evidence();state();print('PASS integration')
