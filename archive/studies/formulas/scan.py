import re,zipfile,glob,io,gzip,hashlib,subprocess,html,unicodedata,json,collections
files=[];seen={};rows={};sources={}
def walk(z,prefix=''):
 for p in z.namelist():
  b=z.read(p);path=prefix+p.replace('Weixiang-Math-R26/','');e=p.split('.')[-1];h=hashlib.sha256(b).hexdigest();files.append([path,len(b),h,seen.get(h,'')])
  if h in seen:continue
  seen[h]=path
  if e=='zip':walk(zipfile.ZipFile(io.BytesIO(b)),path+'!');continue
  if e=='gz':b=gzip.decompress(b)
  if e=='bin' or b'\0' in b[:2000] and e not in ('pdf','docx'):continue
  if e=='pdf':b=subprocess.check_output(['pdftotext','-','-'],input=b)
  if e=='docx':b=zipfile.ZipFile(io.BytesIO(b)).read('word/document.xml')
  s=b.decode('utf8','replace')
  if e in ['html','docx']:s=html.unescape(re.sub('<[^>]+>','',re.sub('</(p|div|tr|w:p|li|h.)>', '\n',re.sub(r'<(script|style).*?</\1>','',s,flags=re.S))))
  sources[path]=s
  for n,l in enumerate(s.splitlines(),1):
   if len(l)>2500 or not re.search(r'[＝=≤≥≠⊆⇒⇔∩∪∑Σ⌈⊕∧∨∈∏]|\\(le|ge|sum|iff|infty|binom|frac)|C\(\w+,',l):continue
   if e in ('py','js','cjs','cs','sql','ps1','nand','diff') and not re.search('[一-龥≤≥∑⇔]',l):continue
   k=re.sub(r'[\s`*]','',l.translate(str.maketrans('＝＋（）','=+()（）'[:4])))
   rows.setdefault(k,[l.strip(),[]])[1].append([path,n])
walk(zipfile.ZipFile(glob.glob('*Math*zip')[0]))
json.dump([files,list(rows.values())],open('a.json','w'));print(len(files),len(seen),len(rows));print(collections.Counter(a[0][0].split('.')[-1] for l,a in rows.values()))
with open('lines','w') as f:
 for i,(l,a) in enumerate(rows.values()):
  if a[0][0].endswith('.md') and len(l)<150:print(i,l,file=f)
