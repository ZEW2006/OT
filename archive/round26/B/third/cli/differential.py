"""B primary review of BX02. Only built-in reviewed formulas run in host processes."""
from pathlib import Path
import os,sys,shutil,tempfile,json,hashlib
R=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(R),str(R/'front/tests')]
import native as host
from front.translate import translate
import wx3 as w
if not __debug__:raise SystemExit('assertions required')
def fixture(lang,kind,reveal=False):
    assert lang in ('py','js','cs','sql') and kind in ('base','offset','mask','bit')
    vars=[('rawsum','((x + y) & 3)')]
    if kind=='offset':
        vars.append(('remv','((rawsum + 2) & 3)'))
    elif kind=='mask':vars.append(('remv','(x + y)'))
    else:vars.append(('remv','rawsum'))
    show={'py':'(not (remv < 2))','js':'(!(remv < 2))','cs':'(!(remv < 2))','sql':'(NOT (remv < 2))'}[lang]
    if kind=='offset':show='(remv < 2)'
    if kind=='bit':show='(((remv >> 0) & 1) '+{'py':'==','js':'===','cs':'==','sql':'='}[lang]+' 1)'
    flag='(e '+{'py':'and','js':'&&','cs':'&&','sql':'AND'}[lang]+' '+show+')'
    outs=[('increment','((remv + '+('3' if kind=='offset' else '1')+') & 3)'),('flag',flag)]
    if reveal:outs.append(('seen','remv'))
    if lang=='py':
        return 'def run(x,y,e):\n'+''.join(f'    {a} = {b}\n' for a,b in vars)+'    return {'+', '.join(f'"{a}": {b}' for a,b in outs)+'}\n'
    if lang=='js':
        return 'function run(x,y,e) {\n'+''.join(f'  const {a} = {b};\n' for a,b in vars)+'  return {'+', '.join(f'{a}: {b}' for a,b in outs)+'};\n}\n'
    if lang=='cs':
        return 'public static class Program {\n public static object Run(int x, int y, bool e) {\n'+''.join(f'   var {a} = {b};\n' for a,b in vars)+'   return new {'+', '.join(f'{a} = {b}' for a,b in outs)+'};\n }\n}\n'
    q='WITH p AS (SELECT :x AS x, :y AS y, :e AS e)'
    prev='p'
    for i,(a,b) in enumerate(vars):
        q+=f', s{i} AS (SELECT *, {b} AS {a} FROM {prev})'
        prev='s'+str(i)
    return q+'\nSELECT '+', '.join(f'{b} AS {a}' for a,b in outs)+' FROM '+prev+';\n'

def expected(i,kind):
    x,y,e=i%4,(i//4)%4,i>=16
    pair=x+y
    k=pair if kind=='mask' else (pair+2*(kind=='offset'))%4
    flag=e and ((k%2==1) if kind=='bit' else (k<2 if kind=='offset' else k>=2))
    return dict(increment=(k+(3 if kind=='offset' else 1))%4,flag=flag,seen=k)

def main():
    data={};summary={}
    inputs=[dict(x=i%4,y=i//4%4,e=i>=16) for i in range(32)]
    a=dict(inputs=[['x','u2'],['y','u2'],['e','bool']],outputs=['increment','flag'],keep=[])
    keep=[{'name':'remv','as':'point','old':['x','y'],'meaning':['add','x','y'],'output':'increment',
           'level':'barrier','outer':['add','$',['lit','u2',1]]}]
    with tempfile.TemporaryDirectory(dir=R/'cli') as td:
        node=shutil.which('node')
        csc=Path(os.environ['SystemRoot'])/'Microsoft.NET/Framework64/v4.0.30319/csc.exe'
        for kind in ('base','offset','mask','bit'):
            plans=set()
            for lang in host.LANGS:
                body=fixture(lang,kind)
                observed=fixture(lang,kind,True)
                pos=len(host.PROCESS_LOG)
                answer=host.execute(lang,observed,inputs,['increment','flag','seen'],Path(td),node,csc)
                rows=[host.typed(row,expected(j,kind),lang=='sql') for j,row in enumerate(answer)]
                assert len(rows)==32
                try:
                    src=translate(lang,body,a)
                    compiled=w.compile_program(src)
                    go=w.bind(compiled)
                    for inp,raw in zip(inputs,rows):
                        assert w.enc(go(inp)['outputs'])==w.enc({k:raw[k] for k in a['outputs']})
                    plans.add(w.digest(compiled))
                    result='ok'
                except ValueError as err:
                    assert kind=='mask' and 'mask' in str(err),str(err)
                    result=str(err)
                try:
                    checked=w.compile_program(translate(lang,body,dict(a,keep=keep)))
                    contract='ok'
                except ValueError as err:
                    contract=str(err)
                assert (contract=='ok')==(kind in ('base','bit')),(kind,lang,contract)
                data[kind+'-'+lang]=dict(source=body,instrumented=observed,host=answer,vm=result,keep=contract,
                    processes=host.PROCESS_LOG[pos:])
            assert len(plans)==(0 if kind=='mask' else 1)
            diffs=[j for j,x in enumerate(rows) if (x['increment'],x['flag'])!=(expected(j,'base')['increment'],expected(j,'base')['flag'])]
            mid=[j for j,x in enumerate(rows) if x['seen']!=expected(j,'base')['seen']]
            summary[kind]=dict(final_differences=diffs,point_differences=mid,plans=sorted(plans))
    # Independently count the pairs with e enabled. The omitted mask
    # changes the flag at sum 4 or 5, never at 6; the wrong bit differs on 1/2.
    missed_mask=[x+4*y+16 for y in range(4) for x in range(4) if x+y in (4,5)]
    bad_bit=[x+4*y+16 for y in range(4) for x in range(4) if x+y in (1,2,5,6)]
    assert summary['mask']['final_differences']==missed_mask
    assert summary['bit']['final_differences']==bad_bit
    assert [len(x['final_differences']) for x in summary.values()]==[0,0,5,8]
    assert len(summary['offset']['point_differences'])==32
    print(json.dumps(dict(summary=summary,host_rows=512,inputs=inputs,raw=data),indent=2))
if __name__=='__main__':main()
