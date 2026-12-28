"""Reconstruct the R15 dependency test from 0.1 data. Standard library only."""
from pathlib import Path
import itertools,struct,collections,sys,zipfile
def run(data,n):
 rows=list(struct.iter_unpack('<BHHH',data))
 full=(1<<(1<<n))-1
 assert len(rows)==full+1
 I={sum(1<<i for i in range(1<<n) if i>>k&1) for k in range(n)}
 assert {i for i,r in enumerate(rows) if r[0]==0}==I
 old={i:set()for i in I};new={i:set()for i in I}
 unrolled={i:0 for i in I}
 freq=collections.Counter();gains=collections.Counter()
 changes=0
 for t in sorted(set(range(full+1))-I,key=lambda x:rows[x][0]):
  d,tree,l,r=rows[t]
  assert full^(l&r)==t and max(rows[l][0],rows[r][0])+1==d
  old[t]=old[l]|old[r]|{t}
  possible=sorted((old[t]-{t})|I)
  options={(a,b):new[a]|new[b]|{t} for a,b in itertools.combinations_with_replacement(possible,2) if full^(a&b)==t and 1+max(rows[a][0],rows[b][0])==d}
  assert (l,r) in options
  common=set.intersection(*options.values())
  picks=[k for k,v in options.items() if v==common]
  assert picks and common<=old[t]
  choose=(l,r) if (l,r)in picks else min(picks)
  new[t]=options[choose]
  unrolled[t]=1+unrolled[choose[0]]+unrolled[choose[1]]
  changes+=int(choose!=(l,r))
  freq[len(options)]+=1
  gains[len(old[t])-len(new[t])]+=1
 totals=[sum(map(len,old.values())),sum(map(len,new.values()))]
 print('arity',n,'parent counts',dict(freq),'rewired',changes,'saved gates histogram',dict(gains),'sum',totals,'trees',sum(r[1]for r in rows),sum(unrolled.values()))
if __name__=='__main__':
 if not __debug__:raise SystemExit('assertions required')
 prefix='history/R22/original/language/data/'
 if len(sys.argv)>1:
  with zipfile.ZipFile(sys.argv[1]) as f:
   for n in range(1,5):run(f.read(prefix+'canon%d.bin'%n),n)
 else:
  for n in range(1,5):run(Path(prefix+'canon%d.bin'%n).read_bytes(),n)

import io,csv,json,struct,sys,zipfile,collections
from pathlib import Path
def bridge(read):
 old3=list(struct.iter_unpack('<BHHH',read('history/R22/original/language/data/canon3.bin')))
 def closure(outputs,T):
  seen=set();pending=list(outputs)
  while pending:
   t=pending.pop()
   if T[t][0] and t not in seen:
    seen.add(t);pending.extend(T[t][2:])
  return seen
 counts=collections.Counter()
 for r in csv.DictReader(io.StringIO(read('history/R25/boundary/chains3.csv').decode('utf-8-sig'))):
  h=int(r['H']);f=int(r['F_lifted'])
  s=closure([h],old3)
  assert (f in s)==bool(int(r['F_visible']))
  assert closure(s,old3)==s and old3[f][0]>0 and h!=f
  counts[f in s]+=1
 print('present/absent',counts[True],counts[False])
 assert counts[True]==65 and counts[False]==235
 assert closure([248],old3)=={15,119,248}
 alt=old3[:]
 for t,a,b in json.loads(read('history/R25/boundary/summary.json'))['example']['alternative_path_for_xor']:
  assert 255^(a&b)==t and old3[t][0]==1+max(old3[a][0],old3[b][0])
  alt[t]=(old3[t][0],None,a,b)
 for t,(depth,_,a,b) in enumerate(alt):
  if depth:assert 255^(a&b)==t and depth==1+max(alt[a][0],alt[b][0])
 s=closure([150],old3)
 assert 102 not in s and 102 in closure([150],alt)
 print('N2 old output set',sorted(s),'new dependencies',sorted(closure(s,alt)),'cost',len(s),len(closure(s,alt)),'single',len(closure([150],alt)))
 assert len(closure(s,alt))>len(s)
 print('N3 old output set',sorted(closure([248],old3)))
if __name__=='__main__':
 if len(sys.argv)>1:
  with zipfile.ZipFile(sys.argv[1]) as f:bridge(f.read)
 else:bridge(lambda p:Path(p).read_bytes())
