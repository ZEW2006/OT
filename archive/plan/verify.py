"""Portable verification. Python 3.10+ and NumPy for the optional full port sweep."""
from pathlib import Path
import sys,csv,json,hashlib,subprocess,itertools
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
root=Path(__file__).resolve().parent
def data(p):return (root/p).read_bytes()
def rows(p):return list(csv.DictReader(data(p).decode('utf-8-sig').splitlines()))
def check(cond,what):
 if not cond:raise ValueError(what)
def task(pair):
 script,log=pair
 out=subprocess.run([sys.executable,'-B',script],cwd=root,capture_output=True,timeout=240)
 check(out.returncode==0,(script,out.stderr.decode('utf-8','replace')[:400]))
 clean=lambda s:s.decode('utf-8-sig').replace('\r','').strip()
 if log in ['lab.json','growth.json','logs/FAMILY.txt','logs/EXAMPLES.txt']:
  check(json.loads(out.stdout)==json.loads(data(log)),script)
 else:check(clean(out.stdout)==clean(data(log)),script)
 return script
def inventory():
 def sig(w,c):
  steps=[0]
  for j in w:steps.append(steps[-1]+(1 if j=='3' else -1))
  low,high=min(steps),max(steps)
  return (w.count('1')==len(w),len(w)+w.count('1')+2*w.count('2'),None if high-low>c else (low,high,steps[-1]))
 paths=[''.join(w) for m in range(1,9) for w in itertools.product('123',repeat=m)]
 old={}
 for w in paths:old.setdefault(sig(w,3),w)
 ts=[]
 for c in range(3,9):
  ts.append((len({sig(w,c) for w in paths}),sum(sig(w,c)!=sig(old[sig(w,3)],c) for w in paths)))
 check(ts==[(310,0),(464,2548),(572,3936),(628,4828),(651,5138),(651,5138)],ts)
 print('Inventory',ts)
def run():
 check(sys.flags.optimize==0,'Run without -O')
 subprocess.run([sys.executable,'-B',str(root/'unpack.py')],check=True)
 for line in data('SHA256SUMS.txt').decode().splitlines():
  h,f=line.split('  ',1)
  check(hashlib.sha256(data(f)).hexdigest()==h,f)
 print('Package hashes OK')
 for f,n in [('agenda38',38),('checks',109),('timeline',31),('history',730),('references',1044),('candidates',31),('papers',16)]:
  check(len(rows('tables/'+f+'.csv'))==n,f)
 for folder in (root/'CLI').iterdir():
  r=json.loads((folder/'receipt.json').read_text(encoding='utf-8'))
  for name,key in [('answer.txt','reply_sha256'),('request.txt','prompt_sha256')]:
   check(hashlib.sha256((folder/name).read_bytes()).hexdigest()==r[key],name)
 x={int(r['deleted']):int(r['X']) for r in rows('history/R22/original/language/data/family.csv')}
 w={int(r['g']):int(r['weight']) for r in rows('evidence/formula.csv')}
 check(len(x)==187 and x=={g:sum(v for k,v in w.items() if (k&g)==k) for g in x} and x[1<<17]==337,'family')
 z=rows('evidence/cubes.csv');check(len(z)==358,'cubes')
 for r in z:
  k=len(r['pattern'])-r['pattern'].count('*');w=r['pattern'].count('1')
  d=min(2*(2*k-w-1).bit_length(),1+2*(k-1).bit_length())
  check((d,d-1 if k>1 else w)==(int(r['d_one']),int(r['d_zero'])),r)
 inventory()
 tasks=[('lab.py','lab.json'),('growth.py','growth.json'),('triple187.py','logs/FAMILY.txt'),('proof/count.py','logs/COUNT.txt'),('proof/upper.py','logs/INTERFACE.txt'),('ports/examples.py','logs/EXAMPLES.txt')]
 if '--full' in sys.argv:tasks.append(('ports/directions.py','logs/PORTS.txt'))
 with ThreadPoolExecutor(max_workers=4) as pool:
  for name in pool.map(task,tasks):print('PASS',name)
 print('PASS: 187 masks, 716 depths, 6 CLI receipts, references and paper indexes')
if __name__=='__main__':run()