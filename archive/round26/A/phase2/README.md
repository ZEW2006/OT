# A 线第二批　核验和交卷入口

主报告为 REPORT.md，129 条分组结果和单项深度公式见 DEPTH.md。新研究均在本目录。原版、首批表和旧结论保持原样。两路监督只收到经检查的公开摘要，不作外部逐行验收。状态以本副本 desk.py 为准。

## 文件选择

| 想核对的内容 | 从这里看 |
|---|---|
| N3 最小深度、最少门数、装饰性引用 | N3.json、n3.py、n3audit/README.md。n3audit 的 CSV 用十六进制，其余主表用十进制 |
| 保护旧命中或追求总命中 | retention/preserve.csv 与 retention/maximize.csv 为两份完整表。retention/cases.csv 是逐链得失，retention_check.py 核对上界 |
| 两路盲算独立复验 | blind/notes.md、blind/blindopt.py、blind/blindbound.py、blind/tables.csv、blind/hits.csv、blind/cuts.json |
| 129 条逐项最小值 | cases129.csv。X 为按指定深度要求无解。weak、exact 分别为有影响与完整响应。cone 仅看 H 的图，table 要求全表其余点最浅，free 允许内部加深 |
| 逐门、逐项达界证书 | depth129.json 中的 cone、only_H_table、free、free_table、host。strong-roots.json 为完整响应且其余最浅的图。strong129.json 为内部可加深目标图，strong-full129.json 为逐请求不同的补全表 |
| 旁路、连带加深与宿主对照 | collateral.csv、audit/results/depths.csv、audit/results/witness.jsonl。宿主独立命名与跨段真值唯一分列 |
| 全部 300 链的完整响应公式 | theorem.py、theorem300.json。每条单独构造，不承诺合并后共表 |
| 三种判据的逐行检验 | score-summary.csv、all-interventions.csv、semantic300.csv、profiles114.csv |
| 原任务与纠偏 | protocol.md、n3-followup.md、audit/、n3audit/、retention/。两个隔离子任务的旧内存交卷按文字补存，新增的深度与回退复核另存各自原稿、输出与更正 |
| 结果模板与审阅 | result.json、receipts.json。台账文件位于上一级 R26-A，服务原始回复在相邻 review 目录 |

## 统计分母

每格依次为命中链数、至少命中一条的 H 数、至少命中两条的 H 数。这里只比较给定实表或选图，完整响应的列不声明全局最优。保住原版一项指与 0.1 命中清单有交集。全部输出组都不增门是另一个约束。

| 见证 | 真祖先及替换有影响 | 完整外层响应 | 与原版按完整响应交集 |
|---|---:|---:|---:|
| 0.1 | 65 / 59 / 6 | 52 / 46 / 6 | 52 |
| 逐项所选图 | 171 / 90 / 36 | 58 / 52 / 6 | 52 |
| 分目标所选图 | 145 / 90 / 35 | 56 / 50 / 6 | 47 |
| 首批推荐表 | 140 / 90 / 30 | 56 / 50 / 6 | 47 |
| blindopt | 140 / 90 / 30 | 21 / 21 / 0 | 15 |
| blindbound | 140 / 90 / 30 | 42 / 36 / 6 | 33 |
| N3 从头补表 | 101 / 64 / 17 | 33 / 26 / 7 | 32 |
| 保留优先 | 139 / 89 / 30 | 56 / 49 / 7 | 46 |
| 总数优先 | 140 / 89 / 31 | 56 / 49 / 7 | 46 |

## 从副本的 A 目录复核

使用 Python 3.10 以上标准库并保留断言。前七条只核验已交文件。rebuild.py 在本目录临时副本中重新运行 17 个入口并比对 28 件数据，最后核对结果模板中的散列。临时副本退出即清理，不调用外部服务。

~~~powershell
python -B -X utf8 R26-A/phase2/blind/crosscheck.py
python -B -X utf8 R26-A/phase2/n3.py
python -B -X utf8 R26-A/phase2/verify_depth.py
python -B -X utf8 R26-A/phase2/verify_strong.py
python -B -X utf8 R26-A/phase2/theorem.py
python -B -X utf8 R26-A/phase2/retention_check.py
python -B -X utf8 R26-A/phase2/receipts.py
python -B -X utf8 R26-A/phase2/rebuild.py
python -B -X utf8 ../desk.py A verify
python -B -X utf8 ../desk.py A status
~~~

A011 的监督原文首行中断，下一行有且仅有一个完整的 JSON 对象，两行均为黄灯。extract_A011.py 逐字节核对抽出的完整行，没有补全残句、改色或重新请求。第二批使用本目录 receipts.py 一并核查两个批次，旧版索引程序保持原样。原始回复、任务标识、UTC 时间和各页可在 review 中按编号定位。未安装钩子。

未证内容包括完整响应目标下的最优共表、其他深度分配的保留代价、更一般的接线模型和实际维护效果。原议程状态不变。
