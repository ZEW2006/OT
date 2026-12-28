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

- [chronicle/01-origins/unique_directional_pl_research_v2.md](../../../chronicle/01-origins/unique_directional_pl_research_v2.md)
- [evidence/audit.json](../../../history/evidence/audit.json)
- [chronicle/02-lab/Capability-Lab-v0.3.md](../../../chronicle/02-lab/Capability-Lab-v0.3.md)
- [history/R25/results/summary.json](../../../history/R25/results/summary.json)
- [history/R22/original/language/engine.py](../../../history/R22/original/language/engine.py)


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

- [chronicle/Conversation-Excerpts.md](../../../chronicle/Conversation-Excerpts.md)
- [chronicle/01-origins/unique_directional_pl_research_v2.md](../../../chronicle/01-origins/unique_directional_pl_research_v2.md)
- [history/R23/integration/README.md](../../../history/R23/integration/README.md)
- [history/R24/registry/README.md](../../../history/R24/registry/README.md)


## Q22　怎样预留空位才能抵抗未来变化？

**B 主责 · A 复核**　扩展、预留与版本　｜　原定随后，现为备选

**原说明**　四元前三层的 870 个新增目标，已知历史最少追加 470 个名额，49 份指定历史共用清单需 474。 用未参与设计的旧表检验预留方案，同时记录位置、剩余容量和最晚可用层。给出追加名额与旧表变更之间的最优折中。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 部分解决

**历史记录**　原 870 个新目标在已知历史下追加 470 个名额，49 份指定历史共用方案需 474。增长实验又给出 H、W 两组的定向预留方案。未见在未参与设计的旧表上验收。

**本次合读**　早期有六张二到三输入留出历史。分别续接全过，共用一份安排只有三张及时完成。四输入的 470 和 474 属于已选历史集合。

**原验收**　同一预留规则对未见旧表复跑，报告首次超额、额外名额和承受变化范围。

**补充验收**　四输入方案另用整张未见旧表检验，同时记录位置、容量、最晚层和旧定义改动。

**证据入口**

- [chronicle/02-lab/Capability-Lab-v0.5-Acceptance.md](../../../chronicle/02-lab/Capability-Lab-v0.5-Acceptance.md)
- [chronicle/02-lab/Capability-ZeroNext.md](../../../chronicle/02-lab/Capability-ZeroNext.md)
- [chronicle/03-growth/Capability-Growth01.md](../../../chronicle/03-growth/Capability-Growth01.md)
- [history/R22/original/notes/Capability-Growth05.md](../../../history/R22/original/notes/Capability-Growth05.md)
- [History.md](../../../history/History.md)


## Q23　旧定义变更与新点峰值如何交换？

**B 主责 · A 复核**　扩展、预留与版本　｜　原定随后，现为备选

**原说明**　四元从零生成可达峰值 52，冻结指定三元 F 时全表最低 54。另在固定早期 870 条及原预算时，新点峰值为 55。 复验六处旧定义调整，再将同一预留策略用于四到五元的分层样本，查出第一个失效的瓶颈。区分新点峰值与全表峰值。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 部分解决

**历史记录**　三至四输入的六处改动已有 4×64 个组合复核。固定新点峰值 52 的构造时，六处全改才把整表压到 52。冻结 F 时整表最低 54，新点从 55 降到 52 对应追加总量从 1,028 增至 1,037。

**本次合读**　固定旧 F 时可把新点峰值降到 52，全表仍是 54。特定构造改动 6 个旧定义后全表才到 52。

**原验收**　固定旧定义冻结范围，按可改行数绘出新点与全表两条峰值曲线，保留失效见证。

**补充验收**　不同冻结条件分列。将同一预留方法用于四到五输入，保存首次失效的层和点。

**证据入口**

- [chronicle/03-growth/Capability-Growth02.md](../../../chronicle/03-growth/Capability-Growth02.md)
- [chronicle/03-growth/Capability-Growth03.md](../../../chronicle/03-growth/Capability-Growth03.md)
- [chronicle/03-growth/Capability-Growth05.md](../../../chronicle/03-growth/Capability-Growth05.md)
- [history/R22/original/notes/Capability-Growth05.md](../../../history/R22/original/notes/Capability-Growth05.md)


## Q24　146 项能否压缩为可迁移的规律？

**B 主责 · A 复核**　扩展、预留与版本　｜　原定随后，现为备选

**原说明**　按不同解码约定复现表 A，用过 146、70、48、43 项指定。允许换表时四条偏好可零逐项指定，最后一步按编号裁决。 冻结解码器、平局规则、配额生成和候选顺序。分别报告还原 A 和生成新表所需总字节、运行成本及未见表例外率。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 部分解决

**历史记录**　146、70、48、43 是不同规则下复原指定表 A 的逐项指定数。改为生成另一张表时，四条偏好可做到零逐项指定，最后还用编号裁决。

**本次合读**　146、70、48、43 对应复原 A 的不同规则。零指定改选了表。安装过解码器与一次连源码交付会得出不同的节省量。

**原验收**　分开报告复原指定表、生成任意达标表的完整规则描述长度，跨历史冻结试验。

**补充验收**　固定目标和解码器版本，分别报告数据字节、源码字节、执行代价与未见历史的例外。

**证据入口**

- [chronicle/02-lab/Capability-Lab-v0.7-Acceptance.md](../../../chronicle/02-lab/Capability-Lab-v0.7-Acceptance.md)
- [chronicle/02-lab/Capability-R3-Acceptance.md](../../../chronicle/02-lab/Capability-R3-Acceptance.md)
- [chronicle/02-lab/Capability-Zero-Panel.md](../../../chronicle/02-lab/Capability-Zero-Panel.md)
- [history/Review/Weixiang-Agenda-R22.md](../../../history/Review/Weixiang-Agenda-R22.md)
- [History.md](../../../history/History.md)


## Q25　按需加入点会不会把后来的点堵死？

**B 主责 · C 复核**　扩展、预留与版本　｜　原定探索，现为接续

**原说明**　旧规划曾出现局部合法、后续无法补齐的顺序。最终逻辑身份固定也不保证物理地址相同。 打乱同一批到达顺序，再用最不利次序攻击。记录首次失败、最少撤销项和需要预知的未来信息。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 部分解决

**历史记录**　同一初始注册表试两种到达次序，五步 11131 与三步 222 互相占位。按限定全集选择最短代表后次序无关。未测任意容量分配。

**本次合读**　T14 的 127 有 27 个最浅候选，14 个能立即发布，8 个可完成。占满 243 会堵死 140、172、174 的共同需求。

**原验收**　对同批注册请求跑正序、反序及刻意不利次序。比较逻辑身份、规范实现、地址与最小撤销数。

**补充验收**　比较正序、反序及不利顺序。分别报动态地址、定义、首次失败和最少撤销数。

**证据入口**

- [evidence/audit.json](../../../history/evidence/audit.json)
- [evidence/Lab06-report.md](../../../history/evidence/Lab06-report.md)
- [history/R24/registry/README.md](../../../history/R24/registry/README.md)
- [history/R24/registry/canonical.py](../../../history/R24/registry/canonical.py)
- [history/R24/registry/capacity.json](../../../history/R24/registry/capacity.json)


## Q28　同一个半加器能否一次给出和位与进位？

**B 主责 · C 复核**　语言原型与 AI 实测　｜　原定先做，现为回归

**原说明**　0.1 支持一到五输入、单输出。两个分开程序可计算两位，但不会检验共享。 先用一个带名输出对处理四种输入，再加进位输入成为全加器，逐行核对八种输入。记录共享门数、交换输出次序和扩展旧程序时的兼容性。

**22 → 23 → 24 轮**　已解决 → 已解决 → 已解决

**历史记录**　实验接口一次输出具名和位、进位。半加器 4/4，5+2 共 7 门。全加器 8/8，12+6 共享 119 号门，每次实算 17 门。声明顺序、重复功能别名及与原单输出程序的逐行对照通过。

**本次合读**　原型 0.1 的和位 150、进位 232 分开运行。联合执行层复用 119，避免二次计算。

**原验收**　半加器 4 行、全加器 8 行逐行核对，119 号在全加器中只执行一次。

**补充验收**　保留半加器四行和全加器八行，检查输出重排、别名与旧单输出兼容。

**证据入口**

- [history/R22/joint/README.md](../../../history/R22/joint/README.md)
- [chronicle/04-language/WX01-sum.nand](../../../chronicle/04-language/WX01-sum.nand)
- [chronicle/04-language/WX01-majority.nand](../../../chronicle/04-language/WX01-majority.nand)


## Q29　能否让非法接法在编辑时就选不到？

**B 主责 · C 复核**　语言原型与 AI 实测　｜　原定随后，现为回归

**原说明**　目前手写后可能遇到父节点编号错误。用户最早希望违规结构构造不出来。 对比报错、解释变量并建议修复、只提供可以完成目标的下一步。分别量化局部可接、最终有解、实际符合题意。

**22 → 23 → 24 轮**　部分解决 → 已解决 → 已解决

**历史记录**　限定规格与预算，6,831,159 组核对通过。编辑菜单仅给能完成已知规格的下一步，见 editor。

**本次合读**　早期严格构造器拒绝违规父对。后来的菜单还可在指定预算与规格下禁掉局部合法但一定无法补全的动作。

**原验收**　固定原预算与规格重验。新增保留点条件后要独立搜全补全路径，超出规模返回未决。

**补充验收**　加入必须保留的点和预算，独立枚举补全基准。分开测事后报错、修复及事前禁选。

**证据入口**

- [chronicle/02-lab/Capability-Lab-v0.3.md](../../../chronicle/02-lab/Capability-Lab-v0.3.md)
- [evidence/Lab06-report.md](../../../history/evidence/Lab06-report.md)
- [history/R23/editor/README.md](../../../history/R23/editor/README.md)
- [history/R23/editor/results.json](../../../history/R23/editor/results.json)


## Q32　从布尔门走向能复用的程序，第一步够小吗？

**B 主责 · C 复核**　语言原型与 AI 实测　｜　原定随后，现为回归

**原说明**　整数加法需要多位结果。更复杂的程序还必须记住状态或处理失败。 先试两位加法、计数器、库存不足时拒绝扣减。显式传入旧状态并返回新状态，覆盖所有有限输入和两步序列，记录必须逃到宿主语言的步骤。

**22 → 23 → 24 轮**　部分解决 → 部分解决 → 已解决

**历史记录**　限定原题首步。两位加法、计数器、扣减全部 36 单步、132 个传状态两步、528 个独立请求对通过。宿主负责串联与提交。见 state。

**本次合读**　把第二次扣减错接回初始状态，64 例中 24 例出错。成功标记能抓 10 例，漏 14 例。检查最终余量本身也会漏 4 例。

**原验收**　保留 36 单步、132 传状态两步、528 独立请求对。新语言原生状态另立题目。

**补充验收**　保存成功位和余量的成对结果。宿主串联、状态提交与原生语言支持分别标示。

**证据入口**

- [history/R24/state/results.json](../../../history/R24/state/results.json)
- [verify_history.py](../../../history/verify_history.py)
- [history/R24/state/README.md](../../../history/R24/state/README.md)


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

- [evidence/audit.json](../../../history/evidence/audit.json)
- [history/R24/migration/README.md](../../../history/R24/migration/README.md)
- [shared/fixtures.json](../../../history/shared/fixtures.json)
- [history/R24/migration/affected.csv](../../../history/R24/migration/affected.csv)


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

- [chronicle/02-lab/Lab-v0.2-README.md](../../../chronicle/02-lab/Lab-v0.2-README.md)
- [history/R23/semantics/README.md](../../../history/R23/semantics/README.md)
- [chronicle/01-origins/unique_directional_pl_research_v2.md](../../../chronicle/01-origins/unique_directional_pl_research_v2.md)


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

- [chronicle/02-lab/Lab-v0.2-README.md](../../../chronicle/02-lab/Lab-v0.2-README.md)
- [history/R22/properties/README.md](../../../history/R22/properties/README.md)
- [history/R23/integration/README.md](../../../history/R23/integration/README.md)
- [history/R23/ports/README.md](../../../history/R23/ports/README.md)
- [history/R23/integration/axis.py](../../../history/R23/integration/axis.py)
- [history/R24/registry/capacity.json](../../../history/R24/registry/capacity.json)


