"""Read-only integrity and arithmetic checks. Run without -O."""
from pathlib import Path
from collections import Counter
import hashlib, csv, json, itertools, math, re
if not __debug__:raise SystemExit('Run without -O')
root=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def txt(p):return p.read_text(encoding='utf-8-sig')
def read(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def tab(k):return read(root/'tables'/(k+'.csv'))
n=0
for line in txt(root/'SHASUMS.txt').splitlines():
 s,a=line.split('  ',1);p=(root/a).resolve()
 assert root in p.parents and sha(p)==s,a
 n+=1
print('File hashes',n)
src={r['编号']:root/r['包内文件'] for r in tab('sources')}
assert len(src)==114
for r in tab('sources'):assert sha(src[r['编号']])==r['SHA256']
def source(k):
 matches=[p for p in src.values() if p.name.endswith('-'+k)]
 assert len(matches)==1,k
 return matches[0]
items=tab('contents');qs=tab('agenda38')
assert len(items)==51 and len(qs)==38
assert len(tab('checks'))==109 and len(tab('candidates'))==31 and len(tab('disputes'))==17
assert set(re.findall(r'R(\d\d)',' '.join(x['篇签'] for x in items)))=={f'{i:02}'for i in range(1,27)}
for i,x in enumerate(items,1):
 p=root/x['分篇文件'];s=txt(p)
 assert int(x['篇号'])==i and x['标题'] in s and int(x['页码'])==i+4
 assert set(x['原议程'].split())=={q['原题号'] for q in qs if x['篇签'] in q['本卷篇签'].split()}
 for d in x['出处'].split():assert d in src and ('../'+src[d].relative_to(root).as_posix()) in s
assert Counter(x['状态'] for x in qs)=={'已解决':9,'部分解决':23,'尚未解决':3,'已被证伪':3}
print('51 entries, 26 rounds, 38 questions, 114 sources, 109 checkpoints OK')
reviews=[]
for f in (root/'review').glob('*/receipt.json'):
 a=json.loads(txt(f));reviews.append(a)
 assert sha(f.with_name('answer.txt'))==a['reply_sha256'] and sha(f.with_name('request.txt'))==a['prompt_sha256']
 assert a['rc']==0 and a['receipt']['ok']
assert len(reviews)==8 and max(r['started'] for r in reviews)<min(r['ended'] for r in reviews)
print('Eight overlapping review runs OK')
for i in range(8):
 b={k:(i>>j)&1 for j,k in enumerate('xyz')}
 for filename in ['WX01-majority.nand','WX01-sum.nand']:
  d=b.copy()
  for line in txt(source(filename)).splitlines():
   m=re.fullmatch(r'let (\w+) = nand\((\w+), (\w+)\)',line)
   if m:d[m[1]]=1-d[m[2]]*d[m[3]]
   if line.startswith('emit '):
    val=d[line.split()[1]]
    assert val==(sum(b.values())//2 if 'majority' in filename else sum(b.values())%2)
r=read(source('cubes.csv'));assert len(r)==358
for x in r:
 t=x['pattern'];w=t.count('1');k=t.count('0')+w
 h=min(2*(2*k-w-1).bit_length(),1+2*(k-1).bit_length())
 assert (h,(h-1 if k>1 else w))==(int(x['d_one']),int(x['d_zero']))
fc={int(r['deleted']):int(r['X']) for r in read(source('family.csv'))}
fw={int(r['g']):int(r['weight']) for r in read(source('formula.csv'))}
assert fc=={g:sum(v for k,v in fw.items() if k&g==k) for g in fc}
assert len(fc)==187 and fc[131072]==337 and fc[1<<20]==fc[1<<24]==338
assert [sum(c*math.comb(k,i+1) for i,c in enumerate([483,622,369,81])) for k in range(1,5)]==[483,1588,3684,7221]
assert [str(a)+str(b)+str(c) for a,b,c in itertools.product([0,1],repeat=3) if c*(a+b-2*a*b)]==['011','101']
assert 1+9*16*(2**25-1)==4831838065
print('Adder, 716 depths, 187 counts, growth, conflicts and 33-bit count OK')
