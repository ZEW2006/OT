"""WX3.1 independent public controls, run on a disposable copy on Windows."""
from pathlib import Path
import zipfile,hashlib
import os,sys,tempfile,subprocess,shutil,json,sqlite3,itertools,re
sys.dont_write_bytecode=True
base=Path('WX26/B/R26-B/third').resolve()
with tempfile.TemporaryDirectory(dir=Path('work').resolve(),prefix="wx3-test-") as d:
    trial=Path(d)
    root=trial/'third'
    shutil.copytree(base,root)
    for key in ('TEMP','TMP','TMPDIR'):os.environ[key]=d
    for key in list(os.environ):
        if key.startswith(('OPENAI_','CODEX_MCP_','CODEX_API_KEY')):os.environ.pop(key)
    def command(*cmd):
        return subprocess.run([sys.executable,'-B','-X','utf8',*cmd],capture_output=True,cwd=root,timeout=180)
    hr=command('host_probes.py')
    assert hr.returncode==0,hr.stderr[-650:]
    data=json.loads(hr.stdout)
    print('host rerun',data['natural'],data['interventions'],data['runs'],data['differences'],flush=True)
    assert data==json.loads((root/'host-probes.json').read_bytes())
    sys.path[:0]=[str(root),str(root/'front'),str(root/'front/tests')]
    import wx3,translate,native
    node=shutil.which('node')
    csc=Path(os.environ['SystemRoot'])/'Microsoft.NET/Framework64/v4.0.30319/csc.exe'
    # Independent specification. Only these fixed control programs are passed to hosts here.
    samples={
        'py': 'def run(a,b,t):\n    v = ((a + b) & 7)\n    return {"value": v if t else a, "small": v < a}\n',
        'js':'function run(a,b,t){ const v = ((a + b) & 7); return {value:(t ? v : a), small:(v < a)}; }',
        'cs':'public static class Program {public static object Run(int a,int b,bool t){var v=((a + b) & 7); return new {value=(t ? v : a),small=(v < a)};}}',
        'sql':'WITH p AS (SELECT :a AS a,:b AS b,:t AS t), q AS (SELECT *, ((a + b) & 7) AS v FROM p) SELECT (CASE WHEN t THEN v ELSE a END) AS value, (v < a) AS small FROM q;'}
    meta={'inputs':[['a','u3'],['b','u3'],['t','bool']],'outputs':['value','small'],'keep':[]}
    rows=[dict(a=a,b=b,t=t)for a,b,t in itertools.product(range(8),range(8),(False,True))]
    for lang,source in samples.items():
        ir=translate.translate(lang,source,meta)
        invoke=wx3.bind(wx3.compile_program(ir))
        hosts=native.execute(lang,source,rows,meta['outputs'],trial,node,csc)
        for x,y in zip(rows,hosts,strict=True):
            w=invoke(x)['outputs']
            v=(x['a']+x['b'])%8
            expected={'value':v if x['t'] else x['a'],'small':x['a']+x['b']>7}
            if lang=='sql':
                assert y['small'] in (0,1)
                y['small']=bool(y['small'])
            assert wx3.enc(w)==wx3.enc(expected)==wx3.enc(y)
        print('new control',lang,len(rows),'PASS')
    # Switch CLI tests to a clean install containing only both frozen zip files.
    root=trial/'release'
    root.mkdir()
    for zname,info in json.loads((base/'release/sha256.json').read_bytes()).items():
        package=base/'release'/zname
        assert hashlib.sha256(package.read_bytes()).hexdigest()==info['sha256']
        with zipfile.ZipFile(package) as z:
            for p in z.namelist():
                dest=root/p
                assert dest.resolve().is_relative_to(root) and not dest.exists()
                data=z.read(p)
                assert hashlib.sha256(data).hexdigest()==info['files'][p]
                dest.parent.mkdir(exist_ok=True,parents=True)
                dest.write_bytes(data)
    okcount=0
    for case,lang in itertools.product(['n3','n4','stock'],['py','js','cs','sql']):
        folder='front/public/'+case+'/'
        result=command('wxc.py','truth',folder+'program.'+lang,'--meta',folder+'meta.json')
        assert result.returncode==0,(case,lang,result.stderr[-300:])
        okcount+=1
    print('standalone package, fixture truth exit 0',okcount)
    made=command('wxc.py','compile','public/shared.wx3')
    assert made.returncode==0
    (root/'saved.json').write_bytes(made.stdout)
    replay=command('wxc.py','replay','public/shared.wx3','--plan','saved.json')
    assert replay.returncode==0
    print('standalone compile and replay OK')
    orig=(root/'public/shared.wx3').read_text(encoding='utf8')
    z=command('wxc.py','check','public/shared.wx3')
    assert z.returncode==0
    # A changed joint contract leaves both unary contracts untouched.
    (root/'badjoint.wx3').write_text(orig.replace('expect or($both,c)','expect or(not($denied),c)'),encoding='utf8')
    z=command('wxc.py','check','badjoint.wx3')
    print('bad joint (ordinary and unary unchanged) exit',z.returncode)
    assert z.returncode==3
    mismatches=[]
    for lang,words in [('cs',['seed','lock','char','abstract']),('sql',['seed','isnull','notnull'])]:
        for word in words:
            if lang=='cs':
                s='public static class Program {public static object Run(bool a){var '+word+'=(!a); return new {answer='+word+'};}}'
                (trial/'test.cs').write_text(s,encoding='ascii')
                r=subprocess.run([str(csc),'/nologo','/noconfig','/target:library','/out:test.dll','test.cs'],cwd=trial,capture_output=True,timeout=20)
                native_ok=r.returncode==0
                reason=' '.join(sorted(set(re.findall('CS[0-9]+',r.stdout.decode('utf8','replace')))))
            else:
                s='WITH p AS (SELECT :a AS a), q AS (SELECT *, (NOT a) AS '+word+' FROM p) SELECT '+word+' AS answer FROM q;'
                con=sqlite3.connect(':memory:')
                try:
                    assert con.execute(s,{'a':1}).fetchone()==(0,)
                    native_ok=True
                    reason=''
                except sqlite3.OperationalError as e:native_ok=False;reason=str(e)
                con.close()
            m={'inputs':[['a','bool']],'outputs':['answer'],'keep':[]}
            (root/('test.'+lang)).write_text(s,encoding='ascii')
            (root/'meta.json').write_text(json.dumps(m),encoding='ascii')
            r=command('wxc.py','compile','test.'+lang,'--meta','meta.json')
            ok=r.returncode==0
            print(lang,word,'native',native_ok,'WX3.1',ok,reason[:80])
            if ok!=native_ok:mismatches.append([lang,word])
            if word=='seed':assert ok and native_ok
    print('frontend mismatches',mismatches)

