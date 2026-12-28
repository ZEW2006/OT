# 唯向三会话交接补遗

2026 年 12 月 28 日　·　基线为第 25 轮与唯向 0.1　·　适用于 A、B、C 三份独立包

**使用方法**　把本文件和任意一份原交接包放在同一会话。先读原包根目录 START.md，再按下文对应字母补充验收。三个包都有同一份历史。不要合并解压，保留历史原件。这里没有更换规则表，没有把第 26 轮预先判为完成。

## 一　先防止目标跑偏

唯向最初要解决的是如何给功能确定身份和位置，让直接连接受规则约束，让违规结构尽可能在构造时就无法产生。不同点的搭档数可以不同。加入新能力后，还要说清它能接谁、旧实现能否复用，以及组合后旧功能保留到什么程度。

第 25 轮的 300 条组合适合做共同试题。解释完整个语言还需要另查三件事。第一，能否从属性推出连接许可。第二，新增功能能否保留身份、角色、历史承诺和未来扩展范围。第三，这么做对人和 AI 编程究竟有什么收益。

### A　底层理论　补回 Q05，并复核 Q31

- **第一批两件事并行做。** 照原任务书完成 A1.1 和 A1.2。另做最小的 A2 实验。先冻结能读取的属性和信息量，隐藏功能编号及名单，留出整族。比较标量和、函数和、显式常值函数能否接积分。加入单位比例、时钟原点、定义域缺口。输出误放、误拒、未决和最小反例。只完成 114 组搜索时，Q05 仍待交卷。
- **把两种允许条件分开。** 分别判断原表允许、换逐点最浅表可行、要求任意输出组都不增门时可行。附加整表最优或允许加深时再开列。每组标注是单独见证、同一图见证还是全体共用一张表。见下文的 235 条边界。
- **优先保留的下一题。** 在五输入找第 15 轮交集下界第一次不能由任何允许父对达到的点。给出域、深度和所有候选。声称首次失败前要证明更浅层没有失败。在有限样本中没找到只能报范围。此题属于 A 的理论工作，C 复核成本，原 Q31 主责仍归 C。
- **避免只做布尔穷举。** Q03 基本计算单位、Q06 开放规则化简、Q09 元素周期表能否预测未知项，仍然是三道尚未解决的原题。Q07 既要测五输入三真行，也要保留最深层未测族，分列类内不一致和类间碰撞。Q17 同时求最多自由位置数与各位置备选数乘积的最大值。两个目标不能互代。

### B　语言与编译器　补回 Q04 和构造时限制

- **第一批两件事并行做。** 照原任务书做 B1 观察、拒绝和分段计划。另给一项新原生能力与一项组合能力做 B2 登记。原生点写清契约和可信依据，组合点从组成部分推导。逐一测冒名、越权、冲突、失败恢复，定位首个破坏的契约。
- **承接第 24 轮的未完项。** 选两段今天等价、扩展后不同的定义。分别声明仅本版等价、承诺指定扩展范围，保留原步骤与角色映射。试升级、降级、撤销和回放。只保存最终编号或只保存当前最短代表时应能暴露丢失。扩容只是试题，之后移到类型、单位或定义域。
- **把构造时限制列成单独验收。** 在原编辑器小域增加一个必须保留的点和预算。检查下一步菜单是否漏掉可完成路径、是否放过注定失败的路径。把事后报告、建议修复、事前禁选分开计分。只写一个报错器不足以验证新条件下的禁选机制。
- **转译继续留独立记录。** 在从源代码得到最终真值前提取中间点与绑定。分开测试原版无声明兼容、同功能不同角色、同输出不同保留要求、明示分段执行。对编译器无法支持的输入另列原因。新能力先在独立目录试验。四种语言的纯布尔子集成功不能推出任意程序都可转译。
- **回到跨域语言。** Q37 除标量、函数和单位外，单列有界整数溢出、精确多项式、定义域缺口。普通值、异常和无法判定的情况分别验收。Q22–25 的预留量、未见历史、解释规则总字节数和到达顺序各自留数据。

### C　实际应用与独立核验　补回 Q31，保留 Q38 的审稿责任

- **第一批两件事并行做。** C1 对应 Q27。普通程序与同源转译按配对观察，不能重复计作者。保留首错、变更、未改变行、修订与真实工时。另做 C2 对应 Q31，不等 B 交新版本。先核对下文的两种优化，再选定双输出、频率加权及最坏工作负载。
- **Q31 的正反对照要齐。** 正例是第 15 轮的逐点依赖集合包含方案。反例是候选 112。分别报实际共享门数、展开门数、扇出、缓存与延迟、源码改动数、旧版回放。眼下只重做了结构计数，真实运行成本仍未测。若只允许固定几个输出，原定理的必要性需要重审。
- **把 AI 失败交回语言线。** 先按题意、角色、位序、语法、父对、深度、真实退化分类。只在训练题中提出规则。留出题与迁移通过后才能建议换表。保留失败原稿，不以重合成稿冒充首稿。
- **论文另交核对表。** Q38 由 C 牵头、A 复核。对照原稿、已有审稿报告与贡献说明版。逐项区分已有证书、正文已解释、尚需独立评议。列出两类成对检查的相反错误、全局界与覆盖的证明入口、19 张邻表的结构归类、文献新颖性与贡献范围。保留研究参与者 Z.EW、ChatGPT、Codex CLI、Kimi、Gemini 氖（Neon High）的贡献说明，不能自行变更署名或推断已送审。第 22 轮的域内三元充分性晚于原始审稿意见，应单列。

**三个会话共用的结题条件**　每一项回答当前模型、证据、首次失败、还没证明什么。跨会话只交换公开题、冻结后的工具版本和可复核结果。C 的留出答案在收卷前不要外发。缺少样本或求解未决时按实际记录，不调整历史判定。

## 二　原来容易被漏掉的一个关键限制

### 第 15 轮的正面定理

固定功能编号、输入集合和一张无环规则表。每个派生点只算一次，门成本按不同的非输入功能编号数计，每个派生点都允许指定为输出。记 D(t) 为计算 t 需要的全部非输入节点，包含 t 自身。多输出成本是各 D(t) 并集的大小。

在这个模型中，**对所有有限输出组都不多用门，当且仅当每个目标的新依赖集合都是旧依赖集合的子集。** 这项结论比“单个功能都没变贵”强得多。

充分性由集合取并保持包含得到。必要性也可直接查。对一个目标 H，把旧图里的全部非输入节点连同 H 都指定为输出，记这批输出为 S。旧图恰好需要 |S| 个门。新图仍要交出 S 中每一个点。如果 H 还必须引入旧图外的点 F，这批输出就至少需要 |S|+1 个门。

### 与第 25 轮对照得到的推论

原表在 300 条三输入链中保留了 65 条的前置功能，其余 235 条缺少这个功能。按上面允许任意输出组的模型，只要真的把缺失的 F 作为 H 的依赖加回去，就存在一组输出要多用门。**106 条可以通过更换最浅表保留的链也受这条限制。** 另外 129 条还有最浅深度或可达性障碍。原表本身已能保留那 65 条，所以在要求相对原表任意输出组都不增门时，65 条就是该样本的可达上限。

这是两轮已有结果合起来的推论。它不排除特定任务集受益，不指明最小代价，不覆盖只保留元数据、宿主分段传值、改变身份或使用另一种计费方式的情形。别把这项附加要求设为唯向的默认公理。

| 例子 | 可独立核对的结果 | 结论边界 |
|---|---|---|
| N2 异或接异或 | 以第 25 轮给出的两处改接为例，150 的旧依赖组有 12 个输出，改接后同时输出这 12 项需要 23 门。只算 150 时新图用 17 门 | 这是一种合法改接的见证，未证明 23 或 17 最少 |
| N3 与后接或 | 248 的旧图有 15、119、248，缺少 136。要求原三项同时输出且 136 为真祖先，至少 4 门 | 是下界。原最浅图还存在 136 和 248 同深的障碍 |
| N4 与非后接另一函数 | 同为 248，要求保留的点为 119，原图已经满足 | 用最终真值作为唯一缓存键会漏掉 N3 与 N4 的不同承诺 |

### 两个优化实验要分清

| 方案 | 四输入结果 | 能保证什么 |
|---|---|---|
| 第 15 轮依赖集合包含方案 | 从归档 0.1 的 65,536 个功能重建。3,804 处父对改变，4,694 个功能单算省门，0 个变贵。逐项合计 784,521 → 777,176，展开树合计 833,529 → 859,085 | 上述门计费下任意输出组不增门。该检查沿用原深度表，不证明整机加速 |
| 候选 112 | 218 个功能单算省门。65263 单算 11 → 10 门，与 61713 联算却从 11 → 12 门 | 单项回归通过，联合负载可退化。迁移所涉及的 268 份源码是另一项统计 |

## 三　另外值得带走的研究结果

| 出处 | 容易被简化掉的内容 | 建议负责人 |
|---|---|---|
| 第 13 轮 | 固定 k 个输入位、其中 w 个要求为真，单模式深度公式对任意输入数成立。两模式取并仍需另证。五元指定范围里只用按位或判断交集会误收 63,660 组，深度条件不能省 | A · Q11、12、26 |
| 第 16 轮 | 在全部布尔功能、免费投影、最浅 NAND 和输入置换对称的假设下，n≥2 时带输入名的最优表至少有 n 张。恒真点的父对就能见证，角色或编号裁决需明说 | A · Q19，B · Q01 |
| 第 19 至 22 轮 | 旧局部 34 对在限定范围内仍有效。放到全域时不能拦住全部坏表。反过来，以固定基准重建局部禁配，在 3,347 张邻表中会误拒 19 张。两个检验的错误方向相反 | A · Q14，C · Q38 |
| 第 20 轮 | 23、105、232、255 四个位置的自由选择数相乘为 324。简化搜索时可固定，恢复计数时要注意是否早已包含。第 25 轮的 114 个最终目标和第 20 轮出现的多个 114 分别计数 | A · Q17 |
| 第 22 至 24 轮 | 同一版本的规则、可复用的计算、调用者权限以及未来扩展承诺各要保存。今天可合并的容量 3 代表到容量 4 后有 2,548 种串出错 | B · Q04、33、37，C · Q35 |
| 第 23 轮 | 608,795 个局部可接动作中有 390,182 个接完后无解。在原预算和规格下可提前排除。尚未证明能推断用户没写出的真实意图 | B · Q29，C · Q27 |

## 四　覆盖核对与证据边界

直接从最初交接 ZIP 的 notes/Weixiang-Agenda.md 抽取题名和说明，逐题核对三个包的 Agenda.csv、Questions.md，再分别查第 22、23、24 轮原始状态表。原文和各轮状态差异均为 0。第 25 轮只补证据。原始优先级为先做 5、随后 25、探索 8。本次重排为首批 4、接续 11、备选 11、回归 9、封存 3。

| 原始研究线 | A 负责 | B 负责 | C 负责 |
|---|---|---|---|
| 语言到底保证什么 | 02、03、05、06 | 01、04 | — |
| 元素分类与共同搭档 | 07–13 | — | — |
| 最优接法与组合冲突 | 14–19 | — | 20 |
| 扩展、预留与版本 | 21、26 | 22–25 | — |
| 语言原型与 AI 实测 | — | 28、29、32、33 | 27、30、31 |
| 走出布尔域与独立审查 | — | 36、37 | 34、35、38 |

旧交接的 A、B、C 曾依次指语言、数学、审稿。本次以三包根目录为准，A 理论，B 语言，C 应用与审查。原题已解决 9、部分解决 23、尚未解决 3、已被证伪 3。Q14、16、20 封存被推翻的强命题，相关的新问题可继续研究。

每包与六份归档逐项核对 649 个文件，含最早交接中的 193 个文件。117 条资料索引中有 7 条指向解压副本（含嵌套的原交接），22 条有同名同大小线索，88 条表中只提供资料库索引。不能把 117 当作全部已打包或全部已复验。早期 31 项能力仅作候选，第 9 项“有／与”未取得足以定字的原始记录。两个名含 v1 的公私压缩包只核实了文件名，当前无法取出内容。不得据此改写语言版本或论文状态。

**按包内路径回查**

- 数学正文见 history/R22/original/language/Weixiang-Math.md，以及 history/R22/original/notes/ 下的 Weixiang-Theory.md、Weixiang-Relations.md、Weixiang-Rescan.md。
- 见证见 history/R25/boundary/ 下的 chains3.csv、summary.json 和 flat.nand。N2 只采用摘要里的两处改接，其他父对维持原版。
- 论文见 history/R22/original/paper/REVIEW.md、history/Review/README.md 与 history/R22/bounds/README.md。另存审稿报告及贡献说明版见 Sources.csv，未把所有索引原件打入三包。
- 实验见 history/R23/editor/README.md、history/R24/registry/README.md、history/R24/migration/README.md、history/R25/START.md。

## 附录　独立复核第 15 轮与 N2 的代码

在任一交接包解压根目录，将以下代码另存为 verify_bridge.py，运行 python -B -X utf8 verify_bridge.py。也可从另一个目录用上述命令末尾追加任一原交接三线 ZIP 的路径。只读历史文件，使用 Python 标准库。保留断言。对一至四输入按原版深度复建满足依赖包含的候选，核对三输入 300 行在原图的出现情况，重放 N2。没有重新穷举五输入或求解第 26 轮的共同可行性。

~~~python
"""Reconstruct the R15 dependency test from 0.1 data. Standard library only."""
from pathlib import Path
import itertools,struct,collections,sys,zipfile
def run(data,n):
 rows=list(struct.iter_unpack('<BHHH',data))
 full=(1<<(1<<n))-1
 assert len(rows)==full+1
 I={sum(1<<i for i in range(1<<n) if i>>k&1) for k in range(n)}
 assert {i for i,r in enumerate(rows) if r[0]==0}==I
 old={i:set()for i in I};new={i:set()for i in I}
 unrolled={i:0 for i in I}
 freq=collections.Counter();gains=collections.Counter()
 changes=0
 for t in sorted(set(range(full+1))-I,key=lambda x:rows[x][0]):
  d,tree,l,r=rows[t]
  assert full^(l&r)==t and max(rows[l][0],rows[r][0])+1==d
  old[t]=old[l]|old[r]|{t}
  possible=sorted((old[t]-{t})|I)
  options={(a,b):new[a]|new[b]|{t} for a,b in itertools.combinations_with_replacement(possible,2) if full^(a&b)==t and 1+max(rows[a][0],rows[b][0])==d}
  assert (l,r) in options
  common=set.intersection(*options.values())
  picks=[k for k,v in options.items() if v==common]
  assert picks and common<=old[t]
  choose=(l,r) if (l,r)in picks else min(picks)
  new[t]=options[choose]
  unrolled[t]=1+unrolled[choose[0]]+unrolled[choose[1]]
  changes+=int(choose!=(l,r))
  freq[len(options)]+=1
  gains[len(old[t])-len(new[t])]+=1
 totals=[sum(map(len,old.values())),sum(map(len,new.values()))]
 print('arity',n,'parent counts',dict(freq),'rewired',changes,'saved gates histogram',dict(gains),'sum',totals,'trees',sum(r[1]for r in rows),sum(unrolled.values()))
if __name__=='__main__':
 if not __debug__:raise SystemExit('assertions required')
 prefix='history/R22/original/language/data/'
 if len(sys.argv)>1:
  with zipfile.ZipFile(sys.argv[1]) as f:
   for n in range(1,5):run(f.read(prefix+'canon%d.bin'%n),n)
 else:
  for n in range(1,5):run(Path(prefix+'canon%d.bin'%n).read_bytes(),n)

import io,csv,json,struct,sys,zipfile,collections
from pathlib import Path
def bridge(read):
 old3=list(struct.iter_unpack('<BHHH',read('history/R22/original/language/data/canon3.bin')))
 def closure(outputs,T):
  seen=set();pending=list(outputs)
  while pending:
   t=pending.pop()
   if T[t][0] and t not in seen:
    seen.add(t);pending.extend(T[t][2:])
  return seen
 counts=collections.Counter()
 for r in csv.DictReader(io.StringIO(read('history/R25/boundary/chains3.csv').decode('utf-8-sig'))):
  h=int(r['H']);f=int(r['F_lifted'])
  s=closure([h],old3)
  assert (f in s)==bool(int(r['F_visible']))
  assert closure(s,old3)==s and old3[f][0]>0 and h!=f
  counts[f in s]+=1
 print('present/absent',counts[True],counts[False])
 assert counts[True]==65 and counts[False]==235
 assert closure([248],old3)=={15,119,248}
 alt=old3[:]
 for t,a,b in json.loads(read('history/R25/boundary/summary.json'))['example']['alternative_path_for_xor']:
  assert 255^(a&b)==t and old3[t][0]==1+max(old3[a][0],old3[b][0])
  alt[t]=(old3[t][0],None,a,b)
 for t,(depth,_,a,b) in enumerate(alt):
  if depth:assert 255^(a&b)==t and depth==1+max(alt[a][0],alt[b][0])
 s=closure([150],old3)
 assert 102 not in s and 102 in closure([150],alt)
 print('N2 old output set',sorted(s),'new dependencies',sorted(closure(s,alt)),'cost',len(s),len(closure(s,alt)),'single',len(closure([150],alt)))
 assert len(closure(s,alt))>len(s)
 print('N3 old output set',sorted(closure([248],old3)))
if __name__=='__main__':
 if len(sys.argv)>1:
  with zipfile.ZipFile(sys.argv[1]) as f:bridge(f.read)
 else:bridge(lambda p:Path(p).read_bytes())
~~~
