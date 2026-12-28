# 唯向研究稿 v0.1 ｜ 成对约束能否刻画最优与非门规则表？

2026-12-28　中文研究初稿，未投稿。作者和单位待确认。阅读用 PDF，编辑用 DOCX。交给下一位审稿人时，请保留整个目录并先读 REVIEW.md。

## 最快检验

把 ZIP 解压到普通可写目录，在包含本文件的目录打开终端。Python 3.13.17 是复测版本。第一条命令只依赖标准库和 base.csv。

```sh
python -B witness.py
python -B check.py --tiny
python -B check.py
```

1. witness.py 逐层生成最浅与非门接法，穷举一、二输入表，再重算三输入下选定的 8 张完整表。输出每行依次为选择码、总祖先数、总直接边数、188 的祖先数及其列表。仅 011、101 给出 (1857,435)，另六行为 (1856,435)。检验两个超标组合的每个单点和每对位置都能在六张达标表中找到匹配。该反例不依赖最优性求解器。
2. --tiny 会先按 SHA256.json 检查包内文件，再执行上述见证。若要改稿，请在包外另存 Word 副本。清单记录除自身外的原始文件，只用于检查意外改动。
3. 默认 check.py 还会重算 26 张表附近的局部分析、3,347 张一步邻表的分类以及 19 组三位见证，并把分类与第二种算法已存的公共字段逐行核对。默认不重跑求解器和高开销枚举。运行结束应看到 All requested checks passed。仅通过这一层不能声称已经独立证明全局最优。

## 复核全局界和另一种分类

建议在单独的 Python 虚拟环境中运行。如需完整复算，先安装下列已复测版本。

```sh
python -m pip install ortools==9.15.6755 python-sat==1.9.dev27
python -B check.py --full
```

- lowerC.py 用 CP-SAT 解截断的总祖先数下界。逐目标最小值之和 1,825，全表放松目标最小值 1,856。只有返回 OPTIMAL 才可采纳这个下界。
- lowerE.py 和 support.py 用 CaDiCaL 排除 C ≤ 1,856 且 E ≤ 434 的情形，以及最优表采用其余 2,665 项中任一接法的情形。表的输入置换可见证其余 604 项。随附 .log 记录本轮输出，耗时因机器而异。没有附带独立证明检查器可验的不可满足性证书，超时、异常或 UNKNOWN 均不能作为下界。
- 可选命令 `python -B check.py --enumerate` 另跑 neighbours.py，在含高阶项的相互作用分量内遍历赋值，复用相同多项式的结果。此项仅需标准库，建议预留至少 4 GB 可用内存和数分钟。可与 --full 同用。它和 survey.py 共享展开与换基逻辑，独立的是分类算法。rescues.py 还以集合并逐表复查了全部 19 组反例。

## 数据索引

- base.csv 的三列为目标及其两个父点，对应 data.json 中从零编号的第 1 号表，选择码 100。三输入投影编号 170、204、240。第 i 位取值对应输入行 i，第 0 位是全零行。父对无序，允许自配对。
- data.json 中 tables 存 26 张覆盖见证，allowed 存按目标分组的 604 项已见接法。原始研究材料 Weixiang-Rescan.zip 的 SHA-256 为 e9daf395393aa1420d859ce7770d4ddc48e43723c28b3555dfdc72668306b9e0。复算所需数据已收入本包。
- domain.py、sweep.py、verify_domains.py 与 domains.json 用于最初 26 张表的候选范围及冲突。neighbourhoods.csv 为摘要。coincidences 和 extra 的程序与同名 JSON 保留了辅助核对。
- survey.json 和 neighbours.json 的 rows 共用前九列，首三列给出来源表号、改动位置和新父对。rescued 表示出现误拒，lost 表示出现误放。rescues.json 的 origin 定位一步邻表，edits 给出三个位置及其 0、1 接法，outcomes 存八种编码下的成本增量与祖先数改变的位置。
- 3,367 次单改按保留输入名的整表去重为 3,347 张，其中 7 张也属于最初 26 张。两组均非随机样本。19 是出现误拒的基准表数，不是总体概率。未穷举所有三输入最优表。
