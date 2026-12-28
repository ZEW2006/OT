"""Verify the renamed surface syntax and unchanged semantics. No external inputs."""
import json,subprocess,sys
from pathlib import Path
import ot
from legacy import wxc,wx3
base=Path(__file__).resolve().parent
assert __debug__
valid=rows=bad=0
fails={'gamma':'WRONG_RESPONSE','epsilon':'INEFFECTIVE','delta':'BYPASS','zeta':'OUTER_UNSPECIFIED'}
for f in sorted((base/'examples').glob('*.ot')):
    a=ot.read(f);b=wxc.parse(f.read_text(encoding='utf-8-sig').replace('ot(','wx3(',1))
    assert a==b
    r=subprocess.run([sys.executable,'-B',str(base/'ot.py'),'check',str(f)],capture_output=True)
    if f.stem in fails:
        assert r.returncode==(2 if f.stem=='zeta' else 3) and fails[f.stem] in r.stdout.decode()
        bad+=1;continue
    assert r.returncode==0,f
    plan=wx3.compile_program(a);orig=wx3.compile_program(b)
    assert plan==orig
    wx3.restore(a,json.loads(wx3.enc(plan)))
    if f.stem=='shared':
        assert a==ot.read(f.with_suffix('.wx3'))==wxc.read(f.with_suffix('.wx3'))
    for inp in wx3.all_rows(plan['inputs']):
        u=wx3.run(plan,inp);v=wx3.run(orig,inp)
        assert u==v
        rows+=1
        if f.stem=='shared':
            t=inp['a'] and inp['b']
            assert u['outputs']=={'answer':t or inp['c'],'extra':t and inp['c']}
    valid+=1
assert valid==5 and bad==4
print('OT (Only towards):',valid,'accepted,',bad,'expected non-successes,',rows,'natural rows. Plan compatibility OK.')
