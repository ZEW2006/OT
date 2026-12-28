"""Portable handoff check. Does not change history, use a service or contact another chat."""
import csv,sys,json,hashlib
from collections import Counter,defaultdict
from pathlib import Path
R=Path(__file__).resolve().parent
H=R/'history'
S=R/'shared'
def rows(p):
    with p.open(encoding='utf-8-sig',newline='') as fp:return list(csv.DictReader(fp))
def check():
    if not __debug__:raise SystemExit('Do not use -O')
    manifest=(R/'MANIFEST.sha256').read_text(encoding='utf8').splitlines()
    for line in manifest:
        h,k=line.split('  ',1);assert hashlib.sha256((R/k).read_bytes()).hexdigest()==h,k
    print('PASS manifest',len(manifest))
    items=rows(R/'Agenda.csv')
    old=rows(H/'R24/Weixiang-Agenda-R24.csv')
    assert len(items)==len(old)==38
    assert [x['编号']for x in items]==[f'Q{k:02}'for k in range(1,39)]
    assert Counter(x['主责'] for x in items)==dict(A=19,B=12,C=7)
    assert Counter(x['状态'] for x in items)=={'已解决':9,'部分解决':23,'尚未解决':3,'已被证伪':3}
    for x,o in zip(items,old):
        assert x['原题']==o['原题'] and x['原说明']==o['原文'] and x['状态']==o['第24轮状态']
        assert x['复核'] in 'ABC' and x['复核']!=x['主责']
        for k in x['包内路径'].split('；'):assert (R/k).exists(),k
    assert len(rows(R/'Candidates.csv'))==31 and len(rows(R/'Sources.csv'))==117
    print('PASS ownership 38, candidates 31, source index 117')
    p=H/'R25/boundary'
    raw=rows(p/'chains3.csv')
    assert len(raw)==300 and len(rows(p/'chains4.csv'))==8720
    grouped=defaultdict(list)
    for r in raw:grouped[int(r['H'])].append(r)
    assert len(grouped)==114
    groups=rows(S/'groups114.csv')
    assert len(groups)==114
    hist=Counter()
    for t,g in zip(sorted(grouped),groups):
        parts=grouped[t]
        assert int(g['H'])==t and int(g['chains'])==len(parts)
        possible=sorted(int(x['F_lifted']) for x in parts if int(x['F_possible_in_some_pointwise_shallowest_graph']))
        actual=sorted(int(x['F_lifted']) for x in parts if int(x['F_visible']))
        assert set(actual)<=set(possible)
        assert json.loads(g['individually_possible'])==possible and json.loads(g['original_visible'])==actual
        hist[len(possible)]+=1
    assert hist=={0:24,1:54,2:24,3:1,6:11}
    assert sum(len(g)for g in grouped.values())==300
    print('PASS grouping 300 to 114; 36 targets with >=2 individually possible inner functions')
    sys.path.insert(0,str(H/'R25/baseline'))
    import engine
    fixtures=json.loads((S/'fixtures.json').read_bytes())
    for x in fixtures:
        f,g,h=x['F'],x['G'],x['H']
        a=engine.compile_text(engine.synth(2,f));b=engine.compile_text(engine.synth(2,g))
        q=engine.compile_text(engine.synth(3,h))
        ys=[a.run(w[:2])for w in engine.rows(3)]
        assert sum(bit<<j for j,bit in enumerate(ys))==x['F_lifted']
        vals=[b.run(str(a.run(w[:2]))+w[2])for w in engine.rows(3)]
        assert vals==x['bits']==[q.run(w) for w in engine.rows(3)]
        graph=engine.graph(3,h)
        assert (x['F_lifted'] in graph)==x['original_visible']
        assert x['individually_possible']==any(int(r['F_lifted'])==x['F_lifted'] and int(r['F_possible_in_some_pointwise_shallowest_graph']) for r in grouped[h])
        print('PASS',x['id'],x['F_lifted'],'to',h,q.truth)
    assert fixtures[2]['H']==fixtures[3]['H']==248
    assert fixtures[2]['original_visible']!=fixtures[3]['original_visible']
    assert all(x['rc']==0 for x in json.loads((S/'reruns.json').read_bytes()))
    assert len(list((H/'R22/original').rglob('FILES.json')))>=1
    print('PASS parallel handoff', (R/'TRACK').read_text(encoding='utf8').strip())
if __name__=='__main__':check()
