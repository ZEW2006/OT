"""Correlate local CLI launch/answer records, do not invoke any model."""
from pathlib import Path as P
from datetime import datetime
from collections import defaultdict
import hashlib,json,zipfile
R=P('WX26')
A=R/'A/R26-A/phase3/cli'
B=R/'B/R26-B/third/cli'
def stamp(s):return datetime.fromisoformat(s.replace('Z','+00:00'))
def get(p):return json.loads(p.read_bytes())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def logs(p):return [json.loads(l)for l in p.read_text(encoding='utf-8-sig').splitlines()]
a=get(A/'overlap.json')
b=get(B/'summary.json')
at=get(A/'requests.json')
bt=get(B/'tasks.json')
assert sha(A/'requests.json')==a['requests_sha256']
assert len({x['prompt']for x in at+bt})==9
dispatch={row['id']:row for row in logs(A/'dispatch.jsonl')}
assert len(set(x['pid'] for x in dispatch.values()))==5
samples=defaultdict(lambda:defaultdict(list))
for row in logs(A/'activity.jsonl'):
    for x in row['active']:
        samples[x['task']][x['pid']].append(stamp(row['utc']))
rows={}
for j,d,items in [('A',A,at),('B',B,bt)]:
    p=get(d/'probe.json')
    probe=p['probe'] if j=='A' else json.loads(p['output'].strip().splitlines()[-1])
    assert p['exit']==probe['rc']==0 and probe['reply']=='READY-27' and probe['temp_removed'] and probe['ok']
    print(j,'probe',probe['version'],probe['reply'])
    for x in items:
        k=x['id']
        if j=='A':
            evt=get(d/(k+'.json'))
            raw=d/(k+'.txt')
            z=next(v for v in a['tasks'] if v['task']==k)
            assert evt['start']==dispatch[k]['start']
            assert sha(raw)==z['answer_sha256'] and sha(d/(k+'.json'))==z['diagnostic_sha256']
            tr=evt['reports']
            seen=max(samples[k].values(),key=len)
            assert len(seen)==z['samples'] and min(seen)==stamp(z['observed_from']) and max(seen)==stamp(z['observed_through'])
            window=(min(seen),max(seen))
        else:
            evt=get(d/(k+'-end.json'))
            raw=d/(k+'-raw.txt')
            assert evt==b['reports'][k] and sha(raw)==evt['answer_sha256']
            assert hashlib.sha256(x['prompt'].encode()).hexdigest()==evt['prompt_sha256']
            tr=evt['diagnostics']
            z=max(b['all_child_intervals'][k],key=lambda r:r['samples'])
            assert z==b['official_cli_observed'][k] and z['samples']>3
            window=(stamp(z['first_seen']),stamp(z['last_seen']))
        assert tr[0]['tls_ok'] and tr[-1]['mode']=='public' and tr[-1]['version']==probe['version']
        assert stamp(evt['start'])<=window[0]<window[1]<=stamp(evt.get('end')or evt.get('finish'))
        assert tr[-1]['temp_removed'] and tr[-1]['original_cache_metadata_unchanged']
        ok=tr[-1]['ok']
        assert evt['answer_bytes']==raw.stat().st_size
        if ok:
            assert evt['returncode']==tr[-1]['rc']==0 and raw.stat().st_size>0 and 'agent_message'in tr[-1]['events'] and 'turn.completed'in tr[-1]['events']
        else:assert k=='CLI03' and not raw.stat().st_size and tr[-1]['reason']=='timeout_no_automatic_retry'
        rows[k]=(j,*window,ok)
        print(k,x.get('title')or x.get('topic'),'returned' if ok else 'timeout',evt['answer_bytes'])
for group in ['A','B','AB']:
    g=[row for row in rows.values()if row[0]in group]
    start=max(x[1]for x in g)
    end=min(x[2]for x in g)
    assert end>start
    print(group,'peak',len(g),'successful',sum(x[3]for x in g),'window UTC',str(start.time()),str(end.time()),'seconds',round((end-start).total_seconds(),3))
d=B.parent/'release'
for name,info in get(d/'sha256.json').items():
    assert sha(d/name)==info['sha256']
    with zipfile.ZipFile(d/name) as z:
        assert not z.testzip()
        assert set(z.namelist())==set(info['files'])
        for f,s in info['files'].items():
            assert hashlib.sha256(z.read(f)).hexdigest()==s==sha(B.parent/f)
    print('release identical',name,info['sha256'])

