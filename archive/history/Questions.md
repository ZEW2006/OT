# 38 道原题与本次增补

原题和原说明均来自第 19 轮。先做、随后、探索是原安排。首批、接续、备选、回归、封存是三线现行安排。旧判定按原样保留，涉及限制和更正时使用下方的合读结论及 [矛盾核查](Conflicts.md)。

## Q01　一个坑究竟固定什么？

**B 主责 · A 复核**　语言到底保证什么　｜　原定先做，现为回归

**原说明**　功能编号、输入角色、生成图、源码和版本可以各自变化。 用 x+y 与 y+x、两个等值调用和反序输入各做一对测试。规定哪些必须同编号、同图、同源码，哪些只需行为相同。把约定写成可运行的断言。

**22 → 23 → 24 轮**　已解决 → 已解决 → 已解决

**历史记录**　固定输入角色后，以输入数和真值表编号认功能，版本决定规范图。交换加法两端，和与进位仍为 6、8。等值双名共用 5 门。反序绑定非对称条件时编号从 2 变 4。改局部名仍可编译，只有 strict 要求字节一致。

**第 25 轮**　固定形参角色后，四种受限源语言能生成同一规范文本。另验 150 个端口排列。N3、N4 说明若要保留中间结果，还须存下不同的承诺。

**本次合读**　将能力的逻辑编号、当前父对、发布地址、构造来源及调用实例分开。两队 T14 同样冻结 14 项，仍有 109 个目标父对不同。

**原验收**　同一角色、输入数与版本应生成同一规范图。换序后按角色恢复，缺映射报歧义。

**补充验收**　分开测试行为相同但来源不同、角色错位与同址多次调用。

**证据入口**

- [chronicle/01-origins/unique_directional_pl_research_v2.md](../chronicle/01-origins/unique_directional_pl_research_v2.md)
- [evidence/audit.json](evidence/audit.json)
- [chronicle/02-lab/Capability-Lab-v0.3.md](../chronicle/02-lab/Capability-Lab-v0.3.md)
- [history/R25/results/summary.json](R25/results/summary.json)
- [history/R22/original/language/engine.py](R22/original/language/engine.py)

## Q02　“不能绕路”要禁止到哪一层？

**A 主责 · B 复核**　语言到底保证什么　｜　原定随后，现为回归

**原说明**　二元禁止依赖汇流只能造出 12/16。允许共享后，同一目标仍可只批准一对上游。 以 XOR、半加器为例，同时列最小层数、门数、每个输入到输出的路径数。把无意义的重复与必要的汇流分开验收。

**22 → 23 → 24 轮**　已解决 → 已解决 → 已解决

**历史记录**　严格禁止依赖汇流时，原二元模型最多覆盖 12/16。0.1 固定每点一对父点，允许分支汇流。实测 XOR 最浅 3 层、5 门，x 和 y 各有 2 条路径。半加器进位 2 层、2 门，各 1 条，两个输出合计 7 门。

**第 25 轮**　新问题 A1 涉及是否保留特定前置点。三输入 300 条组合里，原表保留 65，换逐点最浅表另可留 106，余下 129 不能在这些表中保留。

**本次合读**　最早考虑过最短路，后来倾向规定谁能直连。没有免费常量时严格单路径只达 12/16。受检构造器可拒绝双取反绕回，允许共享不会让一个点出现两个生效定义。

**原验收**　保留二元 12/16 与 XOR 汇流反例。另开 A1，只改变必须保留的中间点，别混同唯一路径和唯一规则。

**补充验收**　同时报告每点父对数、源到目标路径数和所保留的真祖先。

**证据入口**

- [chronicle/Conversation-Excerpts.md](../chronicle/Conversation-Excerpts.md)
- [chronicle/02-lab/Capability-Lab-v0.3.md](../chronicle/02-lab/Capability-Lab-v0.3.md)
- [shared/fixtures.json](shared/fixtures.json)
- [history/Review/probe.txt](Review/probe.txt)
- [history/R25/boundary/chains3.csv](R25/boundary/chains3.csv)

## Q03　31 个候选基本能力中，哪些真要原生提供？

**A 主责 · B 复核**　语言到底保证什么　｜　原定随后，现为接续

**原说明**　早期有候选清单，尚未定为公理。对象同一、值相等、可互换值得首先分开。 逐项撤掉一个能力，用其余能力尝试定义。保存构造或不可表达证据。找不到构造时先留空，不能据此宣布不可再分。

**22 → 23 → 24 轮**　尚未解决 → 尚未解决 → 尚未解决

**历史记录**　交接仍把 31 项列为候选。选 NAND 便于穷举，不能据此判定对象同一、值相等、可互换等通用能力能否互相定义。

**本次合读**　原话能确认 31 项规模及同一性和相等的疑问。0.2 提及与、非和复制，未附编号。纯值的重复引用与复制独占资源要分开。

**原验收**　先固定允许的构造语言和观察项，分别撤掉同一性与相等。每项交合法构造、分离见证或未决。可互换单独建关系。

**补充验收**　第 9 项保留待核。先比较同值异对象、同址多次调用、替换后可观察行为，逐项撤除。

**证据入口**

- [chronicle/Conversation-Excerpts.md](../chronicle/Conversation-Excerpts.md)
- [chronicle/02-lab/Lab-v0.2-README.md](../chronicle/02-lab/Lab-v0.2-README.md)
- [Candidates.csv](Candidates.csv)
- [history/R22/original/notes/Weixiang-Agenda.md](R22/original/notes/Weixiang-Agenda.md)

## Q04　新能力能否自报连接范围而不破坏旧规则？

**B 主责 · C 复核**　语言到底保证什么　｜　原定随后，现为首批

**原说明**　用户设想允许真正新增的原生能力，也允许组合旧能力。两类的可信依据不同。 给原生点声明端口、允许的关系和可核验契约。给复合点从内部推导。试加一个冒充既有能力、扩大权限或冲突的点，要求给出首个被破坏的契约。

**22 → 23 → 24 轮**　尚未解决 → 部分解决 → 部分解决

**历史记录**　新接入补货、原子双扣。1,344 项调用及恢复通过，41 例拒绝。9,840 种限定串联按权限、费用和行为分 310 类，43 类存在不同长度。见 registry。

**第 25 轮**　只保留最终真值会抹去局部名。N3、N4 同为 248，要保留的分别为 136 与 119。登记时需要说明观察范围。

**本次合读**　发起人要求允许真正的新能力，同时规定其直连范围。原生点要有独立可信依据，复合点从内部接线推出外部约束。

**原验收**　给一个新原生点及一个复合点走登记、拒绝、旧档恢复。不能只登记最终编号，两个 H=248 的中间点要求要分得开。

**补充验收**　各登记一个原生点和复合点。故意提交身份冲突和扩权声明，验证回放。把扩展范围写入契约。

**证据入口**

- [chronicle/Conversation-Excerpts.md](../chronicle/Conversation-Excerpts.md)
- [chronicle/01-origins/unique_directional_pl_research_v2.md](../chronicle/01-origins/unique_directional_pl_research_v2.md)
- [history/R23/integration/README.md](R23/integration/README.md)
- [history/R24/registry/README.md](R24/registry/README.md)

## Q05　能否由性质推出连线，又不把名单偷藏在性质里？

**A 主责 · B 复核**　语言到底保证什么　｜　原定随后，现为首批

**原说明**　原始例子是加法的结果能否直接接积分。布尔点的搭档只表达门的共同输入。 先声明标量、函数、单位和作用域。检验标量和、函数和、显式常值函数三种情形。隐藏编号和邻接表，在未见能力上预测许可并记误放、误拒与属性长度。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 部分解决

**历史记录**　扣补串联可由前缀最低点、最高点、净位移、权限和总费精确判定。容量 3 下压缩的信息扩到 4 会失效。见 registry/capacity.py。此前时钟原点结论保留。

**第 25 轮**　129 条不可能保留中，57 条由深度直接排除，另 72 条需检查父对可达性。深度条件本身还不够。

**本次合读**　等级合并为最大值会误放 495/5500。标量和 5 m/s、函数和及显式常值函数不能共用一条隐式直连规则。时钟原点遗漏会改变判断。

**原验收**　先限定允许读的属性与信息量，按整族留出。提交误放、误拒和最小不可区分对，禁止隐含邻接表。

**补充验收**　冻结可见属性，留出整族，测试单位、时钟原点、作用域及分段缺口。计属性长度和两类错误。

**证据入口**

- [chronicle/02-lab/Lab-v0.2-README.md](../chronicle/02-lab/Lab-v0.2-README.md)
- [history/R22/properties/README.md](R22/properties/README.md)
- [history/R23/integration/README.md](R23/integration/README.md)
- [history/R23/ports/README.md](R23/ports/README.md)
- [history/R23/integration/axis.json](R23/integration/axis.json)

## Q06　规则能否给出唯一化简结果？

**A 主责 · B 复核**　语言到底保证什么　｜　原定探索，现为备选

**原说明**　指定生成表可令图唯一，开放用户自定义等式还会产生多种化简次序。 在有理多项式和有限布尔表达式中用不同顺序化简。找出同一表达式落入两个终点、循环或证明费用过大的最小例子。

**22 → 23 → 24 轮**　尚未解决 → 尚未解决 → 尚未解决

**历史记录**　固定表给定生成结果。尚无面向用户自定义等式的终止性、不同次序是否收敛或证明代价结论。

**本次合读**　早期资料提出用有向规则排除可化简的绕行。固定表、重写终止、所有次序得到相同终点是三项承诺。

**原验收**　从两条可重叠的化简规则开始，枚举短式所有次序，报告循环、不同终点或有边界的合流证明。

**补充验收**　为有理多项式与短布尔式设置重叠规则。分别记录循环、多个终点、证据长度及预算耗尽。

**证据入口**

- [chronicle/01-origins/unique_directional_pl_research.md](../chronicle/01-origins/unique_directional_pl_research.md)
- [chronicle/01-origins/second_research_report.md](../chronicle/01-origins/second_research_report.md)
- [chronicle/02-lab/Capability-Lab-v0.3.md](../chronicle/02-lab/Capability-Lab-v0.3.md)
- [history/R22/original/notes/Weixiang-Agenda.md](R22/original/notes/Weixiang-Agenda.md)

## Q07　共同性 K 到底识别了什么？

**A 主责 · C 复核**　元素分类与共同搭档　｜　原定先做，现为接续

**原说明**　四元 3,983 个换名类，单用 K 得 3,979 个不同值。二元 0 与 8 连三项都碰撞。 冻结 X、B、K。先搜五元最深层及真值为 1 的行数少的点，父对和搭档按完整环境计算。不同换名类同签名即推翻该范围内的完备性，同时设置简单统计量对照。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 部分解决

**历史记录**　X、B、K 合用分开三输入 79 类和四输入 3,983 类。五输入单真行 32 点分 6 类，双真行 496 点分 28 类，K 单独在两批内都能分清。二输入 0、8 同为 (0,1,4)，通用身份假设已经失败。

**本次合读**　第 9 轮给出 7 与 15 提升后分裂的机制。旧坐标 X/Y/Z 与新 X/B/K 用途不同。双真行 496 点的 28 类另有简单分类法。

**原验收**　封存 K 的构造后再测五输入三真行。单列同类分裂、异类碰撞和成本，不能用训练样本给自身打分。

**补充验收**　同时留出三真行与最深未测族，对照便宜的行位置统计并报告同类分裂。

**证据入口**

- [chronicle/03-growth/Split09-README.md](../chronicle/03-growth/Split09-README.md)
- [chronicle/04-language/Weixiang-Overlap.md](../chronicle/04-language/Weixiang-Overlap.md)
- [history/R22/classes/README.md](R22/classes/README.md)
- [history/R22/original/notes/Weixiang-Overlap.md](R22/original/notes/Weixiang-Overlap.md)

## Q08　多出来的信息来自交集，还是来自数字取值范围？

**A 主责 · C 复核**　元素分类与共同搭档　｜　原定随后，现为备选

**原说明**　K 是逐对交集大小的总和。重复出现的搭档会反复计入。 比较交集、父点搭档数之和与乘积、打乱同层搭档后的对照。用相同位数的编码比较碰撞数，并单列自配项。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 部分解决

**历史记录**　去掉自配贡献后，配上 X、B 仍能区分三、四元全部派生类。四元改用和或积分别仅分 3,979、3,980 类。三元打乱名单的 100 次对照平均分出 78.43 种，却破坏 60.75 类的内部一致性。

**本次合读**　在三输入里，打乱名单后也可得到许多不同的数，却破坏同类内部的一致性。自配和按不同父对重复计数会改变 K。

**原验收**　做等取值数、等描述长度和保度随机对照，输出同一留出族的预测差值。

**补充验收**　先锁同层、等位宽及自配规则，再对比交集、和、积与随机对照。

**证据入口**

- [chronicle/04-language/Weixiang-Rescan.md](../chronicle/04-language/Weixiang-Rescan.md)
- [chronicle/04-language/Weixiang-Overlap.md](../chronicle/04-language/Weixiang-Overlap.md)
- [chronicle/04-language/Weixiang-Agenda.md](../chronicle/04-language/Weixiang-Agenda.md)
- [history/R22/original/notes/Weixiang-Agenda.md](R22/original/notes/Weixiang-Agenda.md)
- [history/Review/Weixiang-Agenda-R22.md](Review/Weixiang-Agenda-R22.md)

## Q09　立方体能否预测空位？

**A 主责 · C 复核**　元素分类与共同搭档　｜　原定随后，现为接续

**原说明**　旧 X、Y、Z 在三元只得到 45 组。分类相同与能预测未知项是两个要求。 遮住整个换名族，连同泄露该族的统计一起移除。只凭可见信息预测层数、必经负担或搭档范围，与频数和深度基线比较。

**22 → 23 → 24 轮**　尚未解决 → 尚未解决 → 尚未解决

**历史记录**　旧坐标在三输入得到 45 组。后续工作核对已知对象的分类，未见连同泄露信息一起遮住整族后的预测结果。

**本次合读**　三输入含投影 46 格，去投影 45 格。旧周期试验检查已知格子内等距排列，尚未回答空位预测。

**原验收**　遮整族并清除反推入口，事先锁定预测对象、负例和基准。若坐标需要答案才可算，记录为泄漏。

**补充验收**　先隐藏整个换名族和间接泄露的统计，锁定要预测的目标与频数、深度基准。

**证据入口**

- [chronicle/03-growth/Cube07-README.md](../chronicle/03-growth/Cube07-README.md)
- [chronicle/03-growth/Period08-README.md](../chronicle/03-growth/Period08-README.md)
- [chronicle/03-growth/Split09-README.md](../chronicle/03-growth/Split09-README.md)
- [history/R22/original/notes/Weixiang-Agenda.md](R22/original/notes/Weixiang-Agenda.md)
- [History.md](History.md)

## Q10　同一类还要补多少端口信息？

**A 主责 · B 复核**　元素分类与共同搭档　｜　原定随后，现为接续

**原说明**　在四元含输入的所有族对中，约 97.43% 的族对在改变相对输入对齐时可能改变输出族。 固定两个父族，改变相对变量配准，求恢复唯一输出族最少还需传哪些对应关系。先验 N(x,x) 与 N(x,y)。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 部分解决

**历史记录**　四输入约 97.43% 的族对受相对端口对齐影响。即便两个父点都属于投影族，N(x,x) 是非 x，N(x,y) 依赖两个输入。最少需要描述多少对应关系仍未知。

**第 25 轮**　具名输入和 150 次重排核验显示角色映射可恢复语义。最少需要几位仍未证明。

**本次合读**　两个同族点仍需相对输入配准。N(x,x) 与 N(x,y) 在自由输入数上已不同。转译重排能恢复原意，但未确定最少配准位数。

**原验收**　固定一个换名类对，先给必须保留的端口对齐信息下界，再给实现该界的编码或差距。

**补充验收**　按允许置换逐组找最小附加信息。为每种不足的配准给出两个不同输出族。

**证据入口**

- [chronicle/04-language/Weixiang-Overlap.md](../chronicle/04-language/Weixiang-Overlap.md)
- [chronicle/04-language/Weixiang-Rescan.md](../chronicle/04-language/Weixiang-Rescan.md)
- [history/R25/START.md](R25/START.md)
- [history/R22/original/notes/Weixiang-Rescan.md](R22/original/notes/Weixiang-Rescan.md)
- [history/R25/results/summary.json](R25/results/summary.json)

## Q11　名单包含何时能真正接手？

**A 主责 · B 复核**　元素分类与共同搭档　｜　原定随后，现为接续

**原说明**　57 和 75 的名单都包含于 121，同搭档 107 却未必生成同一结果。 同时检验输出逐行相同、仍处于最浅层、给定版本允许该接法。加入新起点后重测，给每次失效保留首个搭档和差异行。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 部分解决

**历史记录**　名单包含不保证替换。搭档 107 与 57、121 分别得到 214、150。非空名单已有保持输出和深度的充要判据，要在原搭档能观察的各行等值，且替换后不得变深。

**本次合读**　10 和 34 的共有搭档恰为 42 的名单。另一个例子中 57、75、121 接 107 的结果为 214、180、150。接手有方向。

**原验收**　逐项检验观察位、深度、允许父对。在新增常量或切版后输出第一个无法接手的搭档。

**补充验收**　先核输出、最大父深和版本许可。空名单另列。新增起点后给首个失效行。

**证据入口**

- [chronicle/03-growth/Overlap10-README.md](../chronicle/03-growth/Overlap10-README.md)
- [chronicle/03-growth/Capability-Review11.md](../chronicle/03-growth/Capability-Review11.md)
- [chronicle/04-language/Weixiang-Math.md](../chronicle/04-language/Weixiang-Math.md)
- [history/R22/original/notes/Weixiang-Overlap.md](R22/original/notes/Weixiang-Overlap.md)
- [history/R22/original/notes/Capability-105.md](R22/original/notes/Capability-105.md)

## Q12　三人以上共享时，能否由交集直接推出共用实现？

**A 主责 · C 复核**　元素分类与共同搭档　｜　原定随后，现为备选

**原说明**　五元指定 105 点中 30 点可按 10 组三人共用，保留 30 个身份。原实验只约束指定搭配。 从 187 点族、五个零行的子域继续测三重交集与异深情况。把筛选、分派与额外门数都计入，若开销抵消节省，保留数学结论即可。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 部分解决

**历史记录**　五元指定 105 点中，75 点无异点完整接手，30 点可分为 10 个三人组，须保留各自身份。187 点族和五个零行子域已有两替身交集检验，异深情况会影响结论。

**本次合读**　105 个原点中 30 个分十组。代表族的 186 个不同严格替身共有 1,055,240 个三人组，其中 505,391 组的名单交集恰好还原原名单。五零行更大子域需额外深度条件。

**原验收**　每个共享组分别给共用点、不能少用一个的证据、原功能独立调用的反例。

**补充验收**　检验三者共同可用、独立输出和分派成本。代表族的交集结果不足以推出一般共享收益。

**证据入口**

- [chronicle/03-growth/Capability-105.md](../chronicle/03-growth/Capability-105.md)
- [chronicle/04-language/Weixiang-Math.md](../chronicle/04-language/Weixiang-Math.md)
- [triple187.py](triple187.py)
- [history/R22/original/notes/Capability-105.md](R22/original/notes/Capability-105.md)

## Q13　换掉运算或起点，规律还剩多少？

**A 主责 · B 复核**　元素分类与共同搭档　｜　原定探索，现为备选

**原说明**　新增两个起点已使按位或简化规律出现反例。NAND 与 NOR 存在输入输出取反的对偶。 先用对偶作为程序应通过的校验，再单独加常量、改自配计费或加入另一种非对偶原语。仅在可比较的函数集上比换名类、接手和峰值。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 部分解决

**历史记录**　变换 f*(x)=非 f(非 x) 给出 NAND 与 NOR 的对偶。三输入新增免费 0 时有 78 类却仅 77 个三项签名。加入 XOR 后 42、130 同深同签名。

**本次合读**　与非和或非可由输入输出取反得到对照。加入免费常量、按两个端口计自配或换非对偶原语会改变约束。

**原验收**　以 NAND/NOR 对偶为正对照，把免费 0 与新增 XOR 分开测，列首个签名碰撞或分裂。

**补充验收**　同一可比域分别改变一项条件，逐项列出分类碰撞、接手失败及峰值。

**证据入口**

- [chronicle/02-lab/Capability-Lab-v0.3.md](../chronicle/02-lab/Capability-Lab-v0.3.md)
- [chronicle/04-language/Weixiang-Rescan.md](../chronicle/04-language/Weixiang-Rescan.md)
- [chronicle/04-language/Weixiang-Agenda.md](../chronicle/04-language/Weixiang-Agenda.md)
- [history/Review/Weixiang-Agenda-R22.md](Review/Weixiang-Agenda-R22.md)

## Q14　34 对冲突能否跨基准复用？

**A 主责 · C 复核**　最优接法与组合冲突　｜　原定先做，现为封存

**原说明**　本轮证明只覆盖一张三元基准表和 151 个单改达标选项。 换数张最优表，分别重建自身选项和冲突，先找所有两两兼容但联合失效的最小组合。若要跨表共用同一清单，需再核对选项编号与判断是否一致。

**22 → 23 → 24 轮**　已被证伪 → 已被证伪 → 已被证伪

**历史记录**　被推翻的是“34 对就足以跨基准判定”。在 604 项候选范围内，原 34 对逐对核验都仍然冲突，但 011、101 避开全部 34 对仍超标。原位置上不加辅助变量，最大约束元数恰需 3。1,713 条二元和 159 条三元足够。

**本次合读**　34 对在指定局部域仍有价值。对 011，三个不同补全可以骗过全局成对投影。基准 000 的局部禁配又会误拒 111。

**原验收**　保留 011、101。只有更换候选域、约束语言或引入辅助变量才立新题。

**补充验收**　只封存跨基准充分的强命题。保留两种相反错误和不引入辅助变量的范围。

**证据入口**

- [chronicle/04-language/Weixiang-Agenda.md](../chronicle/04-language/Weixiang-Agenda.md)
- [chronicle/05-paper/Weixiang-v0.1-Review.pdf](../chronicle/05-paper/Weixiang-v0.1-Review.pdf)
- [history/R22/bounds/README.md](R22/bounds/README.md)
- [history/Review/derived/rules34.csv](Review/derived/rules34.csv)
- [history/Review/crosscheck.txt](Review/crosscheck.txt)

## Q15　必须成组才能改变的点有哪些？

**A 主责 · C 复核**　最优接法与组合冲突　｜　原定随后，现为回归

**原说明**　三元跨表有 108 个可变点，其中基准上可单改的有 59 个。22 单改超出 1，联动 235 可恢复。 给余下 49 个点逐个求最少陪同改动数。对各最优接法另建联动清单，检验是否存在必须同时改三处以上的例子。

**22 → 23 → 24 轮**　已解决 → 已解决 → 已解决

**历史记录**　固定 0 号表，逐个求得全部 108 个可变位置及 351 种非原选项的最小改法。59 个位置单改可行，5 个需要再改 1 处，44 个需要再改至少 2 处。39 和 114 最少各陪改 20 处。指定接法时最多需陪改 28 处。

**本次合读**　保留早期配额互斥作为对照。后来的 108 个位置、351 种改法按 0 号表末态最小改动计数，目标函数和配额实验不同。

**原验收**　保留 108 个位置、351 个非原选项的距离及见证，改基准时另立编号。

**补充验收**　另换基准需重算。保留选项级见证和最少陪改的排除证据。

**证据入口**

- [evidence/audit.json](evidence/audit.json)
- [history/Review/README.md](Review/README.md)
- [history/Review/derived/positions.csv](Review/derived/positions.csv)
- [history/Review/derived/choices.csv](Review/derived/choices.csv)

## Q16　所有最优表能否经小步改动彼此到达？

**A 主责 · C 复核**　最优接法与组合冲突　｜　原定随后，现为封存

**原说明**　在本轮限定范围内可按任意顺序撤回无冲突改动。全局空间还有不在范围内的表。 以表为点、一次合法改动为边。逐步将允许同时替换的位置从一处升到两处。若不连通，给出分隔两组的性质及最小跨越代价。

**22 → 23 → 24 轮**　已被证伪 → 已被证伪 → 已被证伪

**历史记录**　被推翻的是“每步至多改一处或两处可以走遍所有最优表”。按 31 号位置是否自配分组，两侧都有达标表。跨组的一步至少改变 6 个位置，且有恰改 6 处的见证。即便每步放宽到 5 处也走不遍。

**本次合读**　跨 31 号分组至少要同时改六处且已有见证。六处能跨界，并未给出全体连通的证明。

**原验收**　31 号分组跨越至少改 6 处。可另问允许改 6 处时全体是否连通，须给路径或分割证书。

**补充验收**　若改题为六步长是否足够，另交全域路径或不可达分割。

**证据入口**

- [history/Review/README.md](Review/README.md)
- [history/Review/derived/cross-31.json](Review/derived/cross-31.json)
- [history/Review/crosscheck.txt](Review/crosscheck.txt)

## Q17　最多能独立选择多少位置？

**A 主责 · C 复核**　最优接法与组合冲突　｜　原定随后，现为接续

**原说明**　含指定基准时为 55，保留旧 25 的全部选项时为 52。跨表总量仅知下界。 在不限定基准的条件下寻找 56 个独立位置，或给出排除证书。分别最大化可变位置数与选项组合总数。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 部分解决

**历史记录**　寻找至少 56 处的阶段目标已超额完成。25 号基准有 60 个可单改位置，能同时独立放开 59 个。第 22 轮得到整个候选域的达标表总数，独立选择问题仍只有跨基准下界 59。

**本次合读**　原先想找 56 个独立位置，25 号表已到 59。四个自由点有 324 组选择，整体精确计数已经包含这项因子。

**原验收**　先问能否独立放开 60 处，给一组可行的双选备选集或可复核上界。

**补充验收**　分别最大化独立位置数和选择数乘积，先查能否独立放开 60 处。

**证据入口**

- [chronicle/04-language/Weixiang-Rescan.md](../chronicle/04-language/Weixiang-Rescan.md)
- [chronicle/tables/neighbourhoods.csv](../chronicle/tables/neighbourhoods.csv)
- [history/R22/bounds/README.md](R22/bounds/README.md)
- [history/R22/bounds/forbidden.csv](R22/bounds/forbidden.csv)
- [history/R22/original/notes/Weixiang-Rescan.md](R22/original/notes/Weixiang-Rescan.md)

## Q18　直接边和所有依赖之间为何有折点？

**A 主责 · C 复核**　最优接法与组合冲突　｜　原定随后，现为备选

**原说明**　三元直接边预算从 423 增到 435，最低总依赖从 1,880 降到 1,856，边际节省依次为 3、2、1、0。 拆出每段实际改变的局部结构，先在四元可完整求解的封闭子问题中寻找边际节省反增的例子。核对下界，避免用拟合代替证明。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 部分解决

**历史记录**　三输入 E 从 423 到 435，最小 C 从 1,880 到 1,856。前 3 步各省 3，中 6 步各省 2，后 3 步各省 1。13 张见证已重算，指定样表前三步均不能单改达档，后九步可以。

**本次合读**　E 预算由 423 到 435，三段边际收益每步为 3、2、1。13 个整数预算点不应都叫折点。

**原验收**　复核 13 个折点见证，再尝试推出斜率的局部结构。拟合与证明分栏。

**补充验收**　先核 13 档见证，再解释三段转换，并在四输入封闭小域查边际收益反增。

**证据入口**

- [chronicle/04-language/Weixiang-Global.md](../chronicle/04-language/Weixiang-Global.md)
- [chronicle/04-language/Weixiang-Rescan.md](../chronicle/04-language/Weixiang-Rescan.md)
- [history/R22/original/notes/Weixiang-Global.md](R22/original/notes/Weixiang-Global.md)
- [history/Review/derived/costs.csv](Review/derived/costs.csv)

## Q19　有多少唯一性来自编号裁决？

**A 主责 · B 复核**　最优接法与组合冲突　｜　原定随后，现为接续

**原说明**　三元按最浅和总成本筛完仍保留大量并列。恒真可由不同输入与其取反生成。 允许端口有真实角色，区分有历史和无历史的任务。统计无法保持换名对称的目标数、必须额外指定的角色位数，禁止以编号先后充当发现的性质。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 部分解决

**历史记录**　恒真点说明对称评分会留下平局。三输入达标表去掉整体输入名后，每类仍对应 6 张有名表。四元有 1,183 个目标无法保留局部对称性，压峰值至 52 还须额外放弃 24 个。

**本次合读**　全对称输入与评分下，恒真点的选择至少给 n 张有名最优表。v0.7 的 32 处编号决胜与后续 12 处依赖不同的表。

**原验收**　将输入角色、历史冻结与编号裁决逐项消融，统计无法保持对称的目标和额外决策位。

**补充验收**　分开角色、历史和编号裁决，说明哪些平局仍需显式信息。

**证据入口**

- [chronicle/04-language/Weixiang-Relations.md](../chronicle/04-language/Weixiang-Relations.md)
- [chronicle/02-lab/Capability-Zero-Panel.md](../chronicle/02-lab/Capability-Zero-Panel.md)
- [chronicle/03-growth/Capability-Growth05.md](../chronicle/03-growth/Capability-Growth05.md)
- [history/R22/original/notes/Weixiang-Relations.md](R22/original/notes/Weixiang-Relations.md)
- [history/R22/bounds/count.json](R22/bounds/count.json)

## Q20　全图总依赖能否代表实际工作量？

**C 主责 · A 复核**　最优接法与组合冲突　｜　原定探索，现为封存

**原说明**　总依赖对每个目标等权求和。多个输出同算时，共享节点只算一次。 比较等权、实际调用频率加权、一次性多输出三种成本排序。找出三种指标选中不同表的最小负载，公布各自适用范围。

**22 → 23 → 24 轮**　已被证伪 → 已被证伪 → 已被证伪

**历史记录**　被推翻的是“全表 C 越小，任意负载工作越少”。同一对输出 149、45，在三张等 E 的表中，全表 C、各调用一次的祖先和、同时计算的门数分别选出三张不同的表。只求 149 时也能反序。

**本次合读**　现有 149 和 45 的三表对照区分全图 C、分别调用的代价与一次联算。C 含输入不含自身，门集合恰好相反。

**原验收**　保留 149、45 三表对照。更换工作负载后，仍分别报全表成本、分算和联算成本。

**补充验收**　保留反例。真实负载另用频率、并集、延迟计费，禁止把结构计数当工时。

**证据入口**

- [chronicle/04-language/Weixiang-Relations.md](../chronicle/04-language/Weixiang-Relations.md)
- [chronicle/04-language/Weixiang-Theory.md](../chronicle/04-language/Weixiang-Theory.md)
- [history/Review/derived/costs.csv](Review/derived/costs.csv)
- [history/Review/probe.txt](Review/probe.txt)

## Q21　每个点需要不同搭档数，能提前算吗？

**A 主责 · C 复核**　扩展、预留与版本　｜　原定随后，现为备选

**原说明**　三元逐点最浅时最低峰值 15，允许一部分变深则可用峰值 4、全表 6 层。五元已有必经负担至少 10,482 的点。 从每点必经目标数出发，加入一组目标争用同一批点的额外负担。先预测，再求解。比较逐点误差和最拥挤点误差。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 部分解决

**历史记录**　增长实验已计入争用。五元前四层的 30 个关键点各必经 955 次，整组还需承担 480 次，最低峰值为 971。完整五元至少 10,482 属于不同范围。三元逐点最浅时峰值 15。

**本次合读**　统一峰值是对照。两种四元点的必经压力分别为 51 和 52。五输入前四层峰值 971，全五元下界 10,482，研究域不同。

**原验收**　事前封存逐点配额预测，给未见点的峰值误差、总误差及瓶颈召回。

**补充验收**　先按每点需求加争用预测并封存，再揭示求解值。报告漏报的拥挤点。

**证据入口**

- [chronicle/03-growth/Capability-Growth03.md](../chronicle/03-growth/Capability-Growth03.md)
- [chronicle/03-growth/Capability-Growth04.md](../chronicle/03-growth/Capability-Growth04.md)
- [chronicle/03-growth/Capability-Growth05.md](../chronicle/03-growth/Capability-Growth05.md)
- [history/R22/original/notes/Capability-Growth05.md](R22/original/notes/Capability-Growth05.md)
- [history/Review/Weixiang-Agenda-R22.md](Review/Weixiang-Agenda-R22.md)

## Q22　怎样预留空位才能抵抗未来变化？

**B 主责 · A 复核**　扩展、预留与版本　｜　原定随后，现为备选

**原说明**　四元前三层的 870 个新增目标，已知历史最少追加 470 个名额，49 份指定历史共用清单需 474。 用未参与设计的旧表检验预留方案，同时记录位置、剩余容量和最晚可用层。给出追加名额与旧表变更之间的最优折中。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 部分解决

**历史记录**　原 870 个新目标在已知历史下追加 470 个名额，49 份指定历史共用方案需 474。增长实验又给出 H、W 两组的定向预留方案。未见在未参与设计的旧表上验收。

**本次合读**　早期有六张二到三输入留出历史。分别续接全过，共用一份安排只有三张及时完成。四输入的 470 和 474 属于已选历史集合。

**原验收**　同一预留规则对未见旧表复跑，报告首次超额、额外名额和承受变化范围。

**补充验收**　四输入方案另用整张未见旧表检验，同时记录位置、容量、最晚层和旧定义改动。

**证据入口**

- [chronicle/02-lab/Capability-Lab-v0.5-Acceptance.md](../chronicle/02-lab/Capability-Lab-v0.5-Acceptance.md)
- [chronicle/02-lab/Capability-ZeroNext.md](../chronicle/02-lab/Capability-ZeroNext.md)
- [chronicle/03-growth/Capability-Growth01.md](../chronicle/03-growth/Capability-Growth01.md)
- [history/R22/original/notes/Capability-Growth05.md](R22/original/notes/Capability-Growth05.md)
- [History.md](History.md)

## Q23　旧定义变更与新点峰值如何交换？

**B 主责 · A 复核**　扩展、预留与版本　｜　原定随后，现为备选

**原说明**　四元从零生成可达峰值 52，冻结指定三元 F 时全表最低 54。另在固定早期 870 条及原预算时，新点峰值为 55。 复验六处旧定义调整，再将同一预留策略用于四到五元的分层样本，查出第一个失效的瓶颈。区分新点峰值与全表峰值。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 部分解决

**历史记录**　三至四输入的六处改动已有 4×64 个组合复核。固定新点峰值 52 的构造时，六处全改才把整表压到 52。冻结 F 时整表最低 54，新点从 55 降到 52 对应追加总量从 1,028 增至 1,037。

**本次合读**　固定旧 F 时可把新点峰值降到 52，全表仍是 54。特定构造改动 6 个旧定义后全表才到 52。

**原验收**　固定旧定义冻结范围，按可改行数绘出新点与全表两条峰值曲线，保留失效见证。

**补充验收**　不同冻结条件分列。将同一预留方法用于四到五输入，保存首次失效的层和点。

**证据入口**

- [chronicle/03-growth/Capability-Growth02.md](../chronicle/03-growth/Capability-Growth02.md)
- [chronicle/03-growth/Capability-Growth03.md](../chronicle/03-growth/Capability-Growth03.md)
- [chronicle/03-growth/Capability-Growth05.md](../chronicle/03-growth/Capability-Growth05.md)
- [history/R22/original/notes/Capability-Growth05.md](R22/original/notes/Capability-Growth05.md)

## Q24　146 项能否压缩为可迁移的规律？

**B 主责 · A 复核**　扩展、预留与版本　｜　原定随后，现为备选

**原说明**　按不同解码约定复现表 A，用过 146、70、48、43 项指定。允许换表时四条偏好可零逐项指定，最后一步按编号裁决。 冻结解码器、平局规则、配额生成和候选顺序。分别报告还原 A 和生成新表所需总字节、运行成本及未见表例外率。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 部分解决

**历史记录**　146、70、48、43 是不同规则下复原指定表 A 的逐项指定数。改为生成另一张表时，四条偏好可做到零逐项指定，最后还用编号裁决。

**本次合读**　146、70、48、43 对应复原 A 的不同规则。零指定改选了表。安装过解码器与一次连源码交付会得出不同的节省量。

**原验收**　分开报告复原指定表、生成任意达标表的完整规则描述长度，跨历史冻结试验。

**补充验收**　固定目标和解码器版本，分别报告数据字节、源码字节、执行代价与未见历史的例外。

**证据入口**

- [chronicle/02-lab/Capability-Lab-v0.7-Acceptance.md](../chronicle/02-lab/Capability-Lab-v0.7-Acceptance.md)
- [chronicle/02-lab/Capability-R3-Acceptance.md](../chronicle/02-lab/Capability-R3-Acceptance.md)
- [chronicle/02-lab/Capability-Zero-Panel.md](../chronicle/02-lab/Capability-Zero-Panel.md)
- [history/Review/Weixiang-Agenda-R22.md](Review/Weixiang-Agenda-R22.md)
- [History.md](History.md)

## Q25　按需加入点会不会把后来的点堵死？

**B 主责 · C 复核**　扩展、预留与版本　｜　原定探索，现为接续

**原说明**　旧规划曾出现局部合法、后续无法补齐的顺序。最终逻辑身份固定也不保证物理地址相同。 打乱同一批到达顺序，再用最不利次序攻击。记录首次失败、最少撤销项和需要预知的未来信息。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 部分解决

**历史记录**　同一初始注册表试两种到达次序，五步 11131 与三步 222 互相占位。按限定全集选择最短代表后次序无关。未测任意容量分配。

**本次合读**　T14 的 127 有 27 个最浅候选，14 个能立即发布，8 个可完成。占满 243 会堵死 140、172、174 的共同需求。

**原验收**　对同批注册请求跑正序、反序及刻意不利次序。比较逻辑身份、规范实现、地址与最小撤销数。

**补充验收**　比较正序、反序及不利顺序。分别报动态地址、定义、首次失败和最少撤销数。

**证据入口**

- [evidence/audit.json](evidence/audit.json)
- [evidence/Lab06-report.md](evidence/Lab06-report.md)
- [history/R24/registry/README.md](R24/registry/README.md)
- [history/R24/registry/canonical.py](R24/registry/canonical.py)
- [history/R24/registry/capacity.json](R24/registry/capacity.json)

## Q26　最浅深度的闭式公式能扩到哪些结构？

**A 主责 · C 复核**　扩展、预留与版本　｜　原定探索，现为备选

**原说明**　已有对固定部分输入位的合取模式及其补函数的深度公式。增加无关变量不降低这类模式的深度。 先推两个模式取并的上下界，用共同位数、冲突位数分层。二到四元穷举出最小失配，再预先写下五元预测。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 部分解决

**历史记录**　单个匹配条件及补函数已有一般深度公式。两个条件取并时，旧统计将 8746 和 12834 分在一起，实际深度为 5 和 4。补记共同要求为真的位数后，五元 639 组内未再混深。

**本次合读**　单个匹配模式的最浅深度取决于固定位数和正位数。8746 和 12834 是两模式旧分类的反例，五元对应项复用了同一结构。

**原验收**　先保留 8746、12834，再为两模式并给可证上下界，在六元保留题上找反例。

**补充验收**　两模式先证上下界，封存六输入预测，避免把同一反例提升后计作独立发现。

**证据入口**

- [chronicle/04-language/Weixiang-Math.md](../chronicle/04-language/Weixiang-Math.md)
- [chronicle/04-language/Weixiang-Rescan.md](../chronicle/04-language/Weixiang-Rescan.md)
- [history/R22/original/language/Weixiang-Math.md](R22/original/language/Weixiang-Math.md)
- [history/R22/original/notes/Weixiang-Rescan.md](R22/original/notes/Weixiang-Rescan.md)

## Q27　AI 写唯向到底省不省返工？

**C 主责 · B 复核**　语言原型与 AI 实测　｜　原定先做，现为首批

**原说明**　初测同一模型重复七题，21 稿初次通过 9，修一次后 14。11 份初稿行为正确却接法未过。 用未见的非对称任务，比较直接写、只写规格再合成、普通实现后规范化三个入口。盲测再改需求，按题目统计首过、回归、改动量和总用时。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 部分解决

**历史记录**　两路 CLI、两题、两次变更共 12 稿。两套判卷全过。4 次变更最小非空白增删，声明式 106、普通式 344。无可靠分入口工时。见 study。

**第 25 轮**　四路 CLI 各写 8 个正例，32 份行为正确，直接通过 4 份。没有新的连续变更对照。程序化转译数据不能计作手写样本。

**本次合读**　先前未识别的两份 v1 包是变更盲测题面库和评测者包，共 24 题。它是评测材料，不能计为 24 次试写。

**原验收**　同题同信息、按完整变更任务计分。独立测功能回归、中间点丢失、返修次数和时间，不用字数替代工时。

**补充验收**　独立评测者按阶段发题。旧库一次变更和拟议的两次变更分开统计，防止新作者接触未来变更。

**证据入口**

- [evidence/external-summary.json](evidence/external-summary.json)
- [history/R24/study/README.md](R24/study/README.md)
- [history/R25/START.md](R25/START.md)
- [history/R22/experiments/README.md](R22/experiments/README.md)
- [history/R23/study/README.md](R23/study/README.md)
- [history/R25/results/cli.json](R25/results/cli.json)

## Q28　同一个半加器能否一次给出和位与进位？

**B 主责 · C 复核**　语言原型与 AI 实测　｜　原定先做，现为回归

**原说明**　0.1 支持一到五输入、单输出。两个分开程序可计算两位，但不会检验共享。 先用一个带名输出对处理四种输入，再加进位输入成为全加器，逐行核对八种输入。记录共享门数、交换输出次序和扩展旧程序时的兼容性。

**22 → 23 → 24 轮**　已解决 → 已解决 → 已解决

**历史记录**　实验接口一次输出具名和位、进位。半加器 4/4，5+2 共 7 门。全加器 8/8，12+6 共享 119 号门，每次实算 17 门。声明顺序、重复功能别名及与原单输出程序的逐行对照通过。

**本次合读**　原型 0.1 的和位 150、进位 232 分开运行。联合执行层复用 119，避免二次计算。

**原验收**　半加器 4 行、全加器 8 行逐行核对，119 号在全加器中只执行一次。

**补充验收**　保留半加器四行和全加器八行，检查输出重排、别名与旧单输出兼容。

**证据入口**

- [history/R22/joint/README.md](R22/joint/README.md)
- [chronicle/04-language/WX01-sum.nand](../chronicle/04-language/WX01-sum.nand)
- [chronicle/04-language/WX01-majority.nand](../chronicle/04-language/WX01-majority.nand)

## Q29　能否让非法接法在编辑时就选不到？

**B 主责 · C 复核**　语言原型与 AI 实测　｜　原定随后，现为回归

**原说明**　目前手写后可能遇到父节点编号错误。用户最早希望违规结构构造不出来。 对比报错、解释变量并建议修复、只提供可以完成目标的下一步。分别量化局部可接、最终有解、实际符合题意。

**22 → 23 → 24 轮**　部分解决 → 已解决 → 已解决

**历史记录**　限定规格与预算，6,831,159 组核对通过。编辑菜单仅给能完成已知规格的下一步，见 editor。

**本次合读**　早期严格构造器拒绝违规父对。后来的菜单还可在指定预算与规格下禁掉局部合法但一定无法补全的动作。

**原验收**　固定原预算与规格重验。新增保留点条件后要独立搜全补全路径，超出规模返回未决。

**补充验收**　加入必须保留的点和预算，独立枚举补全基准。分开测事后报错、修复及事前禁选。

**证据入口**

- [chronicle/02-lab/Capability-Lab-v0.3.md](../chronicle/02-lab/Capability-Lab-v0.3.md)
- [evidence/Lab06-report.md](evidence/Lab06-report.md)
- [history/R23/editor/README.md](R23/editor/README.md)
- [history/R23/editor/results.json](R23/editor/results.json)

## Q30　让 AI 提交错误，能否反过来改好规则表？

**C 主责 · B 复核**　语言原型与 AI 实测　｜　原定随后，现为接续

**原说明**　试用稿启发的三条替换改善 218 个四元功能，影响 268 份规范写法。 把失败按题意、位序、语法、表约束和真实退化分类。只在训练题挖规则，留出题验收，同时压测旧版回放。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 部分解决

**历史记录**　候选 112 的三条替换让 218 个四输入功能省门，涉及 268 份旧写法。F、H、J 末门替换分别从 12、13、8 门降至 10、12、7，仍被原版拒绝。个别双输出反而多用一门。

**第 25 轮**　32 份中直接编译 4 份。对两端排序后共过 12 份，余下 17 份同深但父对不同、3 份绕路。按正确功能编号重新合成 32 份全过。

**本次合读**　被拒的正确草稿启发了 192 种候选策略和候选 112。单项改善不能保证联算改善，三条替换会波及 268 份写法。

**原验收**　将 CLI 失败分为语义、方向、父对、深度、格式。仅在留出任务与旧版迁移均通过时建议候选规则。

**补充验收**　区分用户题意、角色、语法、方向、父对和真实开销。留出题与回放须一起通过。

**证据入口**

- [chronicle/04-language/Weixiang-Pilot.md](../chronicle/04-language/Weixiang-Pilot.md)
- [chronicle/04-language/Weixiang-Rescan.md](../chronicle/04-language/Weixiang-Rescan.md)
- [history/R24/migration/README.md](R24/migration/README.md)
- [history/R25/results/cli.json](R25/results/cli.json)
- [history/R22/original/notes/Weixiang-Pilot.md](R22/original/notes/Weixiang-Pilot.md)
- [history/R24/migration/affected.csv](R24/migration/affected.csv)

## Q31　共享优化能够保住所有输出组合吗？

**C 主责 · A 复核**　语言原型与 AI 实测　｜　原定随后，现为首批

**原说明**　在原有门计费模型，逐点新依赖门集合包含于原集合，可保证任意输出组不增门。四元已有 4,694 个功能受益的候选。 用实际双输出虚拟机复核，再加入扇出、缓存和延迟成本。单独记录源码改写、门数、执行耗时和最差组合。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 部分解决

**历史记录**　复核 65263 单项由 11 门减到 10 门，与 61713 联算由 11 门增至 12 门。见 migration。不能用此例否定逐点依赖包含的充分条件。

**第 25 轮**　四输入的 8,720 条组合只核对原表，其中 1,254 条出现 F。还要分开量化分段代价和共享收益。

**本次合读**　若允许任意输出组，逐点依赖包含是全部联算不增门的充要条件。四输入有 4,694 项省门。候选 112 的 218 项是另一方案。

**原验收**　同一组输出对比单算、联算、扇出和延迟。报告最坏组合，保留 65263 与 61713 的退化。

**补充验收**　四种口径分列。测实际输出组、延迟、缓存和分段传值。保留 N2 的 12→23 见证，不能声称最少。

**证据入口**

- [chronicle/04-language/Weixiang-Theory.md](../chronicle/04-language/Weixiang-Theory.md)
- [history/R24/migration/README.md](R24/migration/README.md)
- [Weixiang-Parallel-Audit.md](Weixiang-Parallel-Audit.md)
- [history/R24/migration/result.json](R24/migration/result.json)
- [history/R22/original/notes/Weixiang-Rescan.md](R22/original/notes/Weixiang-Rescan.md)

## Q32　从布尔门走向能复用的程序，第一步够小吗？

**B 主责 · C 复核**　语言原型与 AI 实测　｜　原定随后，现为回归

**原说明**　整数加法需要多位结果。更复杂的程序还必须记住状态或处理失败。 先试两位加法、计数器、库存不足时拒绝扣减。显式传入旧状态并返回新状态，覆盖所有有限输入和两步序列，记录必须逃到宿主语言的步骤。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 已解决

**历史记录**　限定原题首步。两位加法、计数器、扣减全部 36 单步、132 个传状态两步、528 个独立请求对通过。宿主负责串联与提交。见 state。

**本次合读**　把第二次扣减错接回初始状态，64 例中 24 例出错。成功标记能抓 10 例，漏 14 例。检查最终余量本身也会漏 4 例。

**原验收**　保留 36 单步、132 传状态两步、528 独立请求对。新语言原生状态另立题目。

**补充验收**　保存成功位和余量的成对结果。宿主串联、状态提交与原生语言支持分别标示。

**证据入口**

- [history/R24/state/results.json](R24/state/results.json)
- [verify_history.py](verify_history.py)
- [history/R24/state/README.md](R24/state/README.md)

## Q33　旧版源码能否自动迁移且可回放？

**B 主责 · C 复核**　语言原型与 AI 实测　｜　原定探索，现为回归

**原说明**　同一功能编号在不同输入数或规则版本中可能有不同含义或规范图。 保存输入数、输入顺序、语义、规则版与可观察输出。先回放 268 份受影响程序，再迁移并逐行对照。要求语义差异为零，歧义明确拒绝。

**22 → 23 → 24 轮**　尚未解决 → 尚未解决 → 已解决

**历史记录**　限四输入与 0.1、112。受影响的 268 项双向迁移回迁共 25,728 行零差异，双方错版均拒绝 268 项。见 migration。

**第 25 轮**　从最终编号恢复不能区分 N3 和 N4 的中间要求。迁移试验需增加这对例子。

**本次合读**　早期已区分逻辑编号、父对和追加地址。新版更需保存原始文字、输入绑定、可观察输出和中间承诺。

**原验收**　复验 268 项双向迁移。新格式需另测中间功能丢失、缺版本、缺角色及旧档可恢复性。

**补充验收**　保留 268 项双向回放。测试两份同输出 248、承诺不同的程序在缓存和迁移中能否保持区别。

**证据入口**

- [evidence/audit.json](evidence/audit.json)
- [history/R24/migration/README.md](R24/migration/README.md)
- [shared/fixtures.json](shared/fixtures.json)
- [history/R24/migration/affected.csv](R24/migration/affected.csv)

## Q34　摘要能压到几位，代价是什么？

**C 主责 · A 复核**　走出布尔域与独立审查　｜　原定随后，现为备选

**原说明**　三元特定四搭档、零误放模型，4 位摘要至少误拒 266/506 个合法请求。换观察方式后，区分力会改变。 分别测只看摘要、允许查表、允许拒绝三种接口。计入查表存储、预计算、查询延时。对串行与并行外壳分开给界。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 部分解决

**历史记录**　原题记录的三元、指定四搭档、零误放模型中，4 位摘要至少误拒 506 个合法请求中的 266 个。该界依赖可见信息，不能移用到允许查表的接口。

**本次合读**　纠正“允许查表”的歧义。原试验本来就可读公共规则表，不能借另一渠道识别被摘要隐藏的起点。四位、零误放下至少误拒 266/506。

**原验收**　相同请求分别测纯摘要、可查表、可拒绝三种成本，单列准备成本、内存、误放和误拒。

**补充验收**　固定公共表与观察权，分别测恢复原身份、查公共表、可拒绝和双侧摘要的成本。

**证据入口**

- [chronicle/02-lab/Capability-Lab-v0.4-Codex.md](../chronicle/02-lab/Capability-Lab-v0.4-Codex.md)
- [chronicle/02-lab/Capability-Lab-v0.4-Acceptance.md](../chronicle/02-lab/Capability-Lab-v0.4-Acceptance.md)
- [chronicle/02-lab/Capability-Lab-v0.3.md](../chronicle/02-lab/Capability-Lab-v0.3.md)
- [history/Review/Weixiang-Agenda-R22.md](Review/Weixiang-Agenda-R22.md)
- [History.md](History.md)

## Q35　同一个结果在不同权限下能否共用？

**C 主责 · B 复核**　走出布尔域与独立审查　｜　原定随后，现为回归

**原说明**　返回值相同仍可能有不同状态、日志、权限、成本与失败方式。 测试纯算术共用而授权各自检查的实现。用低权限、高权限和预算不足三类调用交替运行，检查控制流、缓存和错误分支是否改变可观察结果。

**22 → 23 → 24 轮**　尚未解决 → 尚未解决 → 已解决

**历史记录**　限定串行库存模型。开关缓存各 41,128 序列、115,112 事件与无缓存规格相符。9 类故障均检出。见 access。

**本次合读**　封装层不能用出口权限替换入口限制。缓存可以共享纯计算，授权、预算及可观察日志要逐次核对。

**原验收**　保留串行角色和预算交叉测试，仅在新增可观测行为时扩展。暂不建设业务系统。

**补充验收**　串行模型保留负例。若增并发、认证或可观察时间，先重写观察约定再测。

**证据入口**

- [chronicle/02-lab/Lab-v0.2-README.md](../chronicle/02-lab/Lab-v0.2-README.md)
- [history/R24/access/README.md](R24/access/README.md)
- [history/R24/access/reference.json](R24/access/reference.json)

## Q36　定义域和异常是否属于能力身份？

**B 主责 · A 复核**　走出布尔域与独立审查　｜　原定随后，现为回归

**原说明**　(x²−1)/(x−1) 与 x+1 在 x=1 上有区别。早期还出现过空程序与两条空操作在有限预算中分裂。 把定义域、错误和预算纳入接口。用真实可运行的后续步骤区分对象，防止约分、内联或复用吞掉差异。

**22 → 23 → 24 轮**　部分解决 → 已解决 → 已解决

**历史记录**　限定解释器中五字段足以保留后续行为。8,190 个端点通过，见 semantics。

**第 25 轮**　若允许观察中间功能，N3 和 N4 的承诺不同。旧题限定观察范围内的判断仍保留。

**本次合读**　早期提出约分抹去 x=1 的异常。第 23 轮在 630 个上下文中找到 50 处差异。对象身份和数字相等各自有意义。

**原验收**　先复验 8,190 个端点。加入显式输出后，用相同后续操作暴露差异，说明新观察范围。

**补充验收**　保存值、错误、状态、日志与余量。若将中间功能加入观察，原来的等价要重验。

**证据入口**

- [chronicle/02-lab/Lab-v0.2-README.md](../chronicle/02-lab/Lab-v0.2-README.md)
- [history/R23/semantics/README.md](R23/semantics/README.md)
- [chronicle/01-origins/unique_directional_pl_research_v2.md](../chronicle/01-origins/unique_directional_pl_research_v2.md)

## Q37　能否将有限布尔结果迁移到别的可判定领域？

**B 主责 · A 复核**　走出布尔域与独立审查　｜　原定探索，现为接续

**原说明**　目前 NAND 表只描述有限布尔行为，其他领域还缺同一套端到端检验。 先测有界整数、单位换算、精确多项式三个小域。逐个列明等价可判定范围、溢出、强制转换，以及无法判定时的处理。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 部分解决

**历史记录**　有界整数、进位溢出、失败回滚与扩容观察已有实例。3 扩到 4 后 2,548 种旧替换出错。保留前缀极值可跨容量。见 registry/capacity.json。

**第 25 轮**　Python、JavaScript、C#、SQLite 纯布尔子集转译共 1,088 份、8,968 行通过。跨语言相通仍不能推出跨类型或跨单位相通。

**本次合读**　0.2 已有有理系数多项式小域，标量 0 与可积分的零函数分开。第 23 轮还涉及单位和时钟原点。

**原验收**　用显式单位比例、时间原点和定义域缺口测试标量、函数与积分。列出转换规则和首个不合法点。

**补充验收**　明确精确多项式、有界整数、单位和定义域的判等范围。未知、拒绝与错误不能合并。

**证据入口**

- [chronicle/02-lab/Lab-v0.2-README.md](../chronicle/02-lab/Lab-v0.2-README.md)
- [history/R22/properties/README.md](R22/properties/README.md)
- [history/R23/integration/README.md](R23/integration/README.md)
- [history/R23/ports/README.md](R23/ports/README.md)
- [history/R23/integration/axis.py](R23/integration/axis.py)
- [history/R24/registry/capacity.json](R24/registry/capacity.json)

## Q38　哪些结论已达到可发表的证据强度？

**C 主责 · A 复核**　走出布尔域与独立审查　｜　原定探索，现为接续

**原说明**　已有完整构造、有限穷举、求解器判定、待检验猜想四类材料。不同编码可能仍共享后端。 为每条结论保存条件、最小反例、可独立运行的验证器和完整排除证明。另做文献对照和贡献归属核实，再判断新颖性与署名。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 部分解决

**历史记录**　另存的审稿证据与原稿 base.csv、data.json 逐字节一致。本次回放 44 步证明，确认最优成本与 604 项覆盖，排除其余 2,665 项。第 22 轮另有候选域内三元充分性与计数。审稿报告已有文献对照，另有贡献署名版。

**第 25 轮**　第 25 轮的转译与组合实验证据未改变第 22 轮数学证明的适用范围。

**本次合读**　七页初稿、贡献说明版和六页审稿报告分别保留。报告第 5 页区分布尔辅助和三值辅助。44 步复核与第 22 轮域内充分性回答不同问题。

**原验收**　把原稿、后补下界和 604 域内三元证明按输入摘要串起。分别标示复验、外部评议和发表状态。

**补充验收**　保留完整贡献。对齐证书输入、限定域和反例，审稿、新颖性与外部发表分别报告。

**证据入口**

- [chronicle/05-paper/Weixiang-v0.1-Review.pdf](../chronicle/05-paper/Weixiang-v0.1-Review.pdf)
- [chronicle/05-paper/Weixiang-Paper-v0.1-Credits.pdf](../chronicle/05-paper/Weixiang-Paper-v0.1-Credits.pdf)
- [history/R22/bounds/README.md](R22/bounds/README.md)
- [history/Review/README.md](Review/README.md)
- [history/R22/original/paper/README.md](R22/original/paper/README.md)
- [history/Review/audit/verify.py](Review/audit/verify.py)
- [history/R22/check3/README.md](R22/check3/README.md)
