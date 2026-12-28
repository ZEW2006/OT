# 唯向 38 题复核包

打开 Weixiang-Agenda-R22.html 可按编号、状态、研究线与优先级查题。Markdown 版和 agenda.csv 含相同的逐项判定。原清单保存在 original/notes 内，其他历史材料按需选摘。所有文件均是副本，未升级语言或替换原论文。

## 先查哪份证据

| 题号 | 文件与含义 |
|---|---|
| 01、02 | probe.txt 前三行。路径分别按单一依赖边、自配两个端口计数 |
| 14 | derived/rules34.csv 列原局部禁配在整个候选范围内的检验结果。crosscheck.txt 开头是两张漏检坏表 |
| 15 | derived/positions.csv 每个可变位置一行。把最少陪同数筛为正数即得原题所问 49 项。derived/choices.csv 每个不同于 0 号表的接法一行。两份文件都给出一组最短改法 |
| 16 | derived/cross-31.json 等六份文件，每份含两张达标表，所标位置在两表取值不同。比较发生变化的目标编号即可检验跨组代价 |
| 20 | derived/costs.csv 中甲、乙、丙分别为三行，负载是 149 与 45 |
| 38 | verified.txt 是这次在审稿副本中运行 verify.py 与 negative.py 的记录。audit 内保留相应程序、证书与原稿包 |

## 复跑

在解压根目录执行前两条命令。脚本仅重建 derived 内对应的表和见证，建议在新的解压副本中复跑。第一条只需 Python 标准库。第二条另需 python-sat，本次使用 Python 3.13.17 与 python-sat 1.9.dev27。后两条可在 audit 子目录内重验证书，只需标准库。请勿使用 -O 或 -OO，以免关掉断言。

~~~powershell
python -B -X utf8 probe.py
python -B -X utf8 crosscheck.py
Set-Location -LiteralPath audit
python -B -X utf8 verify.py submission.zip
python -B -X utf8 negative.py submission.zip
~~~

表 0 对应 data.json 的 v 与 tables[0]。论文的 base.csv 用于八组选择见证。不能把两者混用。联动距离仅计不同位置，不计内部节点数。最小见证可能有多组，复跑时应验证代价和约束，文件逐字节相同并非必要。

本包保留本次计算所需的最小源文件、原题及主要研究记录。复跑第 22 轮本身的完整证明、网页或五元扫描使用 Weixiang-Research22.zip。第 15、16 题以该轮 1,872 条禁配在 604 项候选上等价于达标为前提。两种 SAT 求解器共用本次编码，本包未另行生成这些新最小距离的不可满足证书。清单 MANIFEST.sha256 只登记包内其他文件。
