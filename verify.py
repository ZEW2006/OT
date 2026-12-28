"""OT working papers. Verify archived files and reproduce finite checks."""
from pathlib import Path
import hashlib,sys,subprocess,json
if not __debug__:raise RuntimeError("Run without -O")
base=Path(__file__).resolve().parent
n=0
for line in (base/'SHA256SUMS.txt').read_text(encoding='utf-8-sig').splitlines():
    h,name=line.split('  ',1)
    p=(base/name).resolve()
    assert base in p.parents and hashlib.sha256(p.read_bytes()).hexdigest()==h,name
    n+=1
print('SHA256 OK:',n)
def run(s):
    f=base/s
    a=subprocess.run([sys.executable,'-B','-X','utf8',str(f)],cwd=f.parent,capture_output=True,check=False)
    if a.returncode:raise ValueError((s,a.stderr.decode('utf8','replace')[-1000:]))
    t=a.stdout.decode('utf-8-sig').strip()
    print(s,'OK')
    return t
print(run('OT/verify_ot.py'))
report=run('replay/01/verify.py')
for r in ['all obstacles 1 minimum labels 1','all obstacles 1 minimum labels 2','all obstacles 125 minimum labels 3']:assert r in report
print(run('replay/02/verify.py'))
print(run('replay/03/local.py'))
print(run('replay/04/certificate.py'))
samples=json.loads(run('replay/04/examples.py'))
assert [(x['queries'],x['fixed'],x['adaptive']) for x in samples if x['f']==44 and x['g']==582]==[('forward',3,3),('inverse',3,3),('both',3,2)]
if '--full' in sys.argv:
    t=run('replay/04/directions.py')
    assert t.splitlines()==(base/'replay/04/expected.txt').read_text(encoding='utf-8-sig').strip().splitlines()
    print('Full 1..4 input port census matched.')
else:print('Use --full (NumPy) to regenerate the full port census.')
print('PASS')
