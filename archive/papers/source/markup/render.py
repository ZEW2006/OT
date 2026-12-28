from pathlib import Path as P
import re,html,json
e=html.escape
U=P(__file__).resolve().parent
def rd(f):return (U/f).read_text(encoding='utf-8-sig')
urls=["https://ntrs.nasa.gov/api/citations/19650021535/downloads/19650021535.pdf#page=104","https://msoeken.github.io/papers/2017_ismvl.pdf","https://msoeken.github.io/papers/2018_dac_2.pdf","https://www.cs.ox.ac.uk/files/4802/GottlobMinimalAIJ.pdf#page=14","https://www.cecs.uci.edu/~papers/compendium94-03/papers/1995/aspdac95/pdffiles/5b_1.pdf","https://people.eecs.berkeley.edu/~alanmi/publications/other/todaes99_wurth.pdf","https://people.eecs.berkeley.edu/~alanmi/publications/2001/tech01_dcs.pdf","https://people.eecs.berkeley.edu/~alanmi/publications/2006/tcad06_map.pdf","https://globals.ieice.org/en_transactions/fundamentals/10.1587/e87-a_12_3134/_p","https://people.eecs.berkeley.edu/~alanmi/publications/2019/iwls19_funenum.pdf#page=3","https://cs.union.edu/~andersm2/research/papers/ad14.pdf#page=7","https://drops.dagstuhl.de/storage/00lipics/lipics-vol119-csl2018/LIPIcs.CSL.2018.20/LIPIcs.CSL.2018.20.pdf#page=9","https://arxiv.org/pdf/2010.07405#page=5","https://oeis.org/A003180","https://files.sciengine.com/pdfs/1009-5896/85C08371BFFE4EE0B729B4206E677995.pdf","https://www.juestc.uestc.edu.cn/article/doi/10.12178/1001-0548.2022064"]
url={str(i+1):s for i,s in enumerate(urls)}
url['17']='https://arxiv.org/abs/2012.05550'
refs={
'2':'Haaswijk W, Testa E, Soeken M, De Micheli G. Classifying Functions with Exact Synthesis. ISMVL, 2017.',
'3':'Haaswijk W, Mishchenko A, Soeken M, De Micheli G. SAT Based Exact Synthesis using DAG Topology Families. DAC, 2018.',
'7':'Mishchenko A. An Experimental Evaluation of Algorithms for Computation of Internal Don’t-Cares in Boolean Networks. Portland State University, 2001, pp. 1–2.',
'8':'Mishchenko A, Chatterjee S, Brayton R. Improvements to Technology Mapping for LUT-Based FPGAs. Berkeley author manuscript, §3.1.',
'9':'Debnath D, Sasao T. Fast Boolean Matching under Permutation by Efficient Computation of Canonical Form. IEICE Trans. Fundamentals, 2004, E87-A(12), 3134–3140.',
'11':'Anderson M, Dawar A. On Symmetric Circuits and Fixed-Point Logics. STACS, 2014, Definition 11 and Lemma 12.',
'12':'Dawar A, Wilsenach G. Symmetric Circuits for Rank Logic. CSL, 2018, 20:9–10. DOI 10.4230/LIPIcs.CSL.2018.20.',
'13':'Dafni N, Filmus Y, Lifshitz N, Lindzey N, Vinyals M. Complexity Measures on the Symmetric Group and Beyond. arXiv:2010.07405v1, 2020, p. 5.',
'17':'Brenner U, Hermann A, Silvanus J. Constructing Depth-Optimum Circuits for Adders and AND-OR Paths. arXiv:2012.05550, 2020.',
'role':'OT 项目，R26-A，第三批。最少角色数的独立审查。原存档 rolelower/conclusion.md，复核程序见 replay/01。',
'cubes':'OT 项目，第 13 轮。唯向数学附录，单模式最小门深。原数据 language/evidence/cubes.csv，副本见 replay/02。',
'depth':'OT 项目，R26-A，第二批。129 条链的精确界与一个通用深度公式，§ 完整外层响应的深度公式。',
'shared':'OT 项目，R26-A，第三批。什么时候保住了一个功能，§1–2。工作表、条件上界与局部父对证书见 replay/03。',
'ports':'OT 项目，R26-A，第三批及后续方向对照。配准的自适应询问与全域复算。完整六列频数与程序见 replay/04。'}
names=['OT-01-Symmetry','OT-02-Depth','OT-03-Interfaces','OT-04-Ports']
(U/'names.json').write_text(json.dumps(names),encoding='utf8')
def ev(s):
 s=e(s)
 for k,v in [('D_F','D<sub>F</sub>'),('F[3−r]','F<sub>3−r</sub>'),('Tⱼ₊₁','T<sub>j+1</sub>'),('Tⱼ','T<sub>j</sub>'),('qᵥ','q<sub>v</sub>'),('D₊','D<sub>+</sub>'),('D₋','D<sub>−</sub>'),('dᵣ','d<sub>r</sub>'),('Sₖ','S<sub>k</sub>'),('Rₖ','R<sub>k</sub>'),('2ʰ','2<sup>h</sup>'),('2ⁱ','2<sup>i</sup>'),('2ʲ','2<sup>j</sup>'),('2¹²','2<sup>12</sup>'),('π⁻¹','π<sup>−1</sup>'),('ρ⁻¹','ρ<sup>−1</sup>')]:s=s.replace(k,v)
 return s
for ix,name in enumerate(names,1):
 no='%02d'%ix
 text=rd(no+'.txt');zh,sub,en,kw,abstract,content=text.split('\n',5)
 pg=content.split('\n@\n')
 doc='<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+no+' · '+zh+' | OT</title><style>'+rd('paper.css')+'</style><body>'
 md=['# '+zh,'## '+sub,'*'+en+'*','OT（Only towards）　·　工作论文 '+no+'　·　2026-12-29　·　v1.0','项目发起与研究问题　Z.EW　｜　资料整理与执笔　ChatGPT','**摘要**　'+abstract,'**关键词**　'+kw]
 for idx,part in enumerate(pg):
  doc+='<section><header><div><b>OT</b><i>Only towards</i></div><span>工作论文　'+no+'　　 /　　 2026.12.29</span></header><main>'
  if not idx:doc+='<div class="intro"><h1>'+zh+'</h1><p class="subtitle">'+sub+'</p><p class="english">'+en+'</p><div class="author"><span><strong>Z.EW</strong>　项目发起与研究问题</span><span>资料整理与执笔　ChatGPT</span></div></div><div class="abstract"><b>摘要　</b>'+ev(abstract)+'<div class="kw"><b>关键词　</b>'+kw+'</div></div>'
  lines=part.strip().splitlines()
  while lines:
   l=lines.pop(0);c=l[:1];a=l[1:]
   if c=='#':
    subsec=bool(re.match(r'\d+\.\d',a));md.append(('### ' if subsec else '## ')+a);doc+='<h2 class="'+('sub' if subsec else '')+'">'+ev(a)+'</h2>'
   elif c=='!':
    t,_,body=a.partition('　');md.append('**'+t+'**　'+body);doc+='<div class="claim"><b>'+ev(t)+'　</b>'+ev(body)+'</div>'
   elif c=='=':
    eq,tag=a.split('|');doc+='<div class="eq"><span>'+ev(eq)+'</span><i>('+tag+')</i></div>';md.append('> '+eq+'　（'+tag+'）')
   elif c=='|':
    rows=[a.split('|')]
    while lines and lines[0].startswith('|'):rows.append(lines.pop(0)[1:].split('|'))
    assert all(len(r)==len(rows[0])for r in rows)
    out=[];doc+='<table>'
    for i,row in enumerate(rows):
     tag='td' if i else 'th';doc+='<tr>'+''.join('<'+tag+'>'+ev(s)+'</'+tag+'>' for s in row)+'</tr>';out.append('| '+' | '.join(row)+' |')
     if i==0:out.append('| '+' | '.join(['---']*len(row))+' |')
    md.append('\n'.join(out));doc+='</table>'
   elif c=='~':doc+='<p class="cap">'+ev(a)+'</p>';md.append('*'+a+'*')
   elif c=='%':
    doc+='<div class="bib">'
    for j,k in enumerate(a.split(),1):
     t=refs[k];p='['+str(j)+']　';link=('<a href="'+e(url[k])+'">'+e(t)+'</a>')if k in url else e(t)
     doc+='<p><b>['+str(j)+']</b>'+link+'</p>';md.append(p+('['+t+']('+url[k]+')' if k in url else t))
    doc+='</div>'
   else:doc+='<p>'+ev(l)+'</p>';md.append(l)
  doc+='</main><footer><span>OT　/　'+zh+'　·　v1.0</span><strong>'+str(idx+1)+'　/　'+str(len(pg))+'</strong></footer></section>'
 (U/(name+'.html')).write_text(doc+'</body></html>',encoding='utf8')
 (U/(name+'.md')).write_text('\n\n'.join(md)+'\n',encoding='utf8')
print(names)