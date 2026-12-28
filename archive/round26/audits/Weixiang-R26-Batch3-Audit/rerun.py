"""Copy submitted trees and run only offline acceptance entries. Python >=3.11, Windows."""
from pathlib import Path as P
import sys,os,shutil,tempfile,hashlib,concurrent.futures as cf,subprocess,time
sys.dont_write_bytecode=True
R=P('WX26').resolve()
assert all((R/k).exists() for k in 'ABC')
with tempfile.TemporaryDirectory(prefix="wx26-check-",dir=P.cwd()/'work') as s:
    root=P(s)/'WX26'
    def copy(k):
        assert not any(p.is_symlink() or getattr(p,'is_junction',lambda:False)() for p in (R/k).rglob('*'))
        shutil.copytree(R/k,root/k)
    def run(item):
        k,commands=item
        temp=P(s)/('tmp'+k)
        temp.mkdir()
        env={n:v for n,v in os.environ.items() if not n.startswith(('OPENAI_','CODEX_API_KEY','CODEX_MCP_'))}
        env.update(TEMP=str(temp),TMP=str(temp),TMPDIR=str(temp),PYTHONDONTWRITEBYTECODE='1',PYTHONUTF8='1')
        failures=[]
        for cmd in commands:
            start=time.monotonic()
            r=subprocess.run([sys.executable,'-B','-X','utf8',*cmd.split()],env=env,cwd=root/k,capture_output=True,timeout=1500)
            out=r.stdout.decode('utf8','replace').replace(s,'<temp>')
            err=r.stderr.decode('utf8','replace').replace(s,'<temp>')
            print(cmd,'exit',r.returncode,'elapsed',round(time.monotonic()-start,2),'s',out[-540:],err[-1050:],flush=True)
            if r.returncode:failures.append(cmd)
        return failures
    with cf.ThreadPoolExecutor(3) as ex:
        list(ex.map(copy,'ABC'))
        shutil.copy2(R/'desk.py',root/'desk.py')
        print('Snapshot ready',flush=True)
        results=list(ex.map(run,{'A':['R26-A/phase3/rebuild.py --four'],'B':['R26-B/third/audit_all.py'],'C':['R26-C/batch3/verify3.py','R26-C/batch3/witness.py']}.items()))

        if any(results):raise SystemExit('Check failed: '+str(results))

