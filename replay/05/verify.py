"""Check OT 05 package bytes, then replay in a temporary directory."""
import hashlib, pathlib, subprocess, sys, tempfile, zipfile
if not __debug__:
    raise RuntimeError("Run without -O.")
here=pathlib.Path(__file__).resolve().parent
archive=here/'OT-05.zip'
expected=(here/'OT-05.sha256').read_text(encoding='ascii').split()[0]
assert hashlib.sha256(archive.read_bytes()).hexdigest()==expected
with tempfile.TemporaryDirectory() as tmp:
    root=pathlib.Path(tmp).resolve()
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        assert all((root/'OT-05') in (root/path).resolve().parents for path in z.namelist())
        z.extractall(root)
    base=root/'OT-05'
    manifest=(base/'SHA256SUMS.txt').read_text(encoding='utf8').splitlines()
    for line in manifest:
        digest,name=line.split('  ',1)
        p=(base/name).resolve()
        assert base in p.parents and hashlib.sha256(p.read_bytes()).hexdigest()==digest,name
    for folder,doc in [('papers','OT-05-Observations.pdf'),('source','OT-05-Observations.md')]:
        external=here.parents[1]/folder/doc
        if external.exists():
            assert external.read_bytes()==(base/doc).read_bytes(),doc
    subprocess.run([sys.executable,'-B','-X','utf8','run.py'],cwd=base,check=True)
    for name in ('capabilities.csv','carry.csv','classes.csv','onecall.csv','links.csv','factor.csv'):
        def txt(data):return data.decode('utf-8-sig').splitlines()
        with zipfile.ZipFile(archive) as z:
            assert txt((base/name).read_bytes())==txt(z.read('OT-05/'+name)),name
    print('OT-05 PASS:',len(manifest),'files verified before replay.')
