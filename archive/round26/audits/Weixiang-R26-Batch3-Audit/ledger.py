from pathlib import Path as P
import json,sqlite3,os,re,datetime,hashlib,collections,importlib.util,sys
sys.dont_write_bytecode=True
R=P('WX26').resolve()
A,B,C=[R/k/('R26-'+k)for k in 'ABC']
D=[A/'phase3',B/'third',C/'batch3']
def read(p):return p.read_text(encoding='utf-8-sig')
def js(p):return json.loads(read(p))
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
spec=importlib.util.spec_from_file_location('desk',R/'desk.py');desk=importlib.util.module_from_spec(spec);spec.loader.exec_module(desk)
db=sqlite3.connect((R/'vault/ledger.sqlite').as_uri()+'?mode=ro',uri=True,timeout=5)
db.row_factory=sqlite3.Row
def rec(k):return desk.states(db,k)

import zipfile
def raw_answer(key,d,role):
    tag=key+'-'+role
    if key[0]=='A':
        t=d/'review'
        query=read(t/(tag+'.txt'))
        submitted=js(t/(tag+'-send.json'))['response']
        raw=js(sorted(t.glob(tag+'-read*.json'))[-1])
        pages=raw['pages']
        assert raw['key']==key and raw['role']==role
    elif key[0]=='B':
        t=d/'review'
        req=js(t/(tag+'-request.json'))
        query=req['prompt']
        submitted=req['submission']
        pages=[it['content']for it in js(t/(tag+'-raw.json'))]
    else:
        t=d/'receipts'
        query=js(t/(key+'-request.json'))[role]
        submitted=js(t/(tag+'-submitted.json'))['reply']
        pages=js(t/(tag+'-raw.json'))['pages']
    if role=='agy':
        sid=json.loads(submitted[0]['text'])['task_id']
        chunks=[json.loads(p[0]['text']) for p in pages]
        assert all(c['task_id']==sid for c in chunks)
        assert chunks[-1]['status']=='completed' and chunks[-1].get('next_offset') is None
        body=''.join(c['answer'] for c in chunks)
    else:
        pieces=[x['text']for p in pages for x in p]
        assert 'Status: complete' in pieces
        body=''.join(pieces[pieces.index('Response Content:')+1:])
    out=json.loads(body[body.index('{'):body.rindex('}')+1])
    assert out==js(d/(tag+'.json'))
    return query.strip(),out
for k,d,lo in zip("ABC",D,[17,21,28]):
    line=R/k;orig=P('WX26')/k
    manifest=orig/'MANIFEST.sha256'
    assert h(line/manifest.name)==h(manifest)
    entries=[l.split('  ',1)for l in read(manifest).splitlines()if l.strip()]
    assert all(h(orig/p)==s==h(line/p) for s,p in entries)
    files=js(d/'result.json')['sha256']
    base=d if k!='C' else d.parent
    assert all(h(base/p)==s for p,s in files.items())
    v=max((R/'vault').glob(k+'-*'))
    head=desk.verify(db,k)
    assert head==js(v/'head.json')
    logs=[json.loads(l) for l in read(v/'events.jsonl').splitlines()]
    actual=[dict(r) for r in db.execute('select * from events where lane=? order by id',(k,))]
    assert [dict(r,data=json.loads(r['data']))for r in actual]==logs
    assert all(h(f)==f.stem for f in v.glob('*.bin'))
    st=rec(k)
    replay=sqlite3.connect(':memory:');replay.row_factory=sqlite3.Row
    replay.execute('create table events(id integer primary key,lane,kind,key,at,data,prev,digest)')
    mismatch=[];errors=[];matches=0
    for row in actual:
        replay.execute('insert into events values(?,?,?,?,?,?,?,?)',tuple(row.values()))
        if row['kind']!='checkpoint':continue
        key=row['key']
        ck=st[key]['checkpoint']
        for p,recfile in ck['evidence'].items():
            digest=recfile['sha256']
            blob=v/(digest+'.bin')
            assert blob.is_file() and blob.stat().st_size==recfile['bytes']
            if not (d.parent/p).is_file() or h(d.parent/p)!=digest:mismatch.append((key,p))
        if int(key[1:])<lo:continue
        for role in ('kimi','agy'):
            try:
                q,r=raw_answer(key,d,role)
                assert q==desk.prompt(replay,k,key,role).strip(),'prompt differs'
                if role in st[key]:assert st[key][role]==r,'body differs'
                else:assert key=='C041' and role=='agy' and re.search(desk.FORBID,desk.enc(r))
                matches+=1
            except Exception as e:errors.append((key,role,type(e).__name__,str(e)[:94],e.__traceback__.tb_next.tb_lineno if e.__traceback__.tb_next else 0))
    print(k,v.name,'original/copy',len(entries),'deliverables',len(files),'checkpoints',len(st),'events',head['events'],'evidence',head['evidence'])
    print('Kimi, AGY, pending AGY',sum('kimi'in x for x in st.values()),sum('agy'in x for x in st.values()),[key for key,x in st.items() if 'agy'not in x])
    print('states',dict(collections.Counter(x['status'] for x in st.values())),'verified new raw answers',matches)
    print('errors',len(errors),errors[:5],'source mismatches',len(mismatch),mismatch[:5],flush=True)
    known={'A':[],'B':[('B002','wx26.py'),('B004','q29/q29.py'),('B005','negative.py'),('B006','negative.py'),('B008','q29/q29.py')],'C':[('C014','batch2/reader.py')]}
    assert not errors and mismatch==known[k]
    if k=='B':
        prior=js(d/'prior.json')
        assert len(prior)==918 and all(h(d.parent/p)==s for p,s in prior.items())
        print('B pre-batch files unchanged',len(prior))
    if k=='C':assert h(d.parent/'batch2/reader.py')==st['C017']['checkpoint']['evidence']['batch2/reader.py']['sha256']
    replay.close()
db.close()

