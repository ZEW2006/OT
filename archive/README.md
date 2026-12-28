# OT 研究档案

**从一个问题开始。** 假设 A 经过 B 到达 C，编译器找到一条更短的直达路线。平时两条路线的输出完全相同。如果调用者明天要把 B 换掉，C 还会按约定变化吗？

[50 条发起人对话摘录](chronicle/Conversation-Excerpts.md) · [最初的四份设计稿](chronicle/01-origins/) · [研究日记 PDF](journal/Weixiang-Journal-v1.pdf) · [38 项议程](agenda.md) · [实验包下载](packages.md) · [当前语言与四篇论文](../README.md)

本档案由 Z.EW 发起的唯向编程语言项目整理而来。现名为 OT（Only towards）。档案截至第 26 轮第三批及后续补验。老文件沿用「唯向」、Weixiang、Capability 和 WX3.1 等名称。各轮结论保留原先的假设和推翻它们的证据。引用建议写明轮次、文件和问题编号。

## 从哪里开始读

| 想看什么 | 入口 |
| --- | --- |
| 从第一轮追到第 26 轮 | [51 篇日记合卷](journal/Weixiang-Journal-v1.md) · [按篇阅读](journal/entries/) · [114 份材料的出处](journal/tables/sources.csv) |
| 按时间回看当年的判断 | [截至第 25 轮的纪事 PDF](chronicle/Weixiang-Chronicle.pdf) · [纪事正文](chronicle/Weixiang-Chronicle.md) · [逐轮时间表](plan/tables/timeline.csv) |
| 从直觉到数学定义 | [原始构想](history/Origins.md) · [31 个候选能力](plan/tables/candidates.csv) · [早期实验](history/Lab.md) · [增长规律](history/Growth.md) · [证明及限定](history/Proofs.md) |
| 公式从何而来，有什么含义 | [82 组关系及出处](studies/formulas/Formulas.csv) · [推导和用途](plan/tables/formulas.csv) · [数学图册](studies/Weixiang-Math-Atlas.html) · [离线实验页](early/) |
| 哪些判断被推翻或修订 | [17 项分歧核查](plan/tables/disputes.csv) · [历史矛盾对照](history/Conflicts.md) · [187 项重算](plan/tables/family.csv) |
| 语言如何长成 | [第一个加法程序](chronicle/04-language/WX01-README.md) · [0.1 原始实验包](https://github.com/ZEW2006/OT/releases/download/ot-archive-r26/Weixiang-0.1.zip) · [WX3.1 语法](round26/B/third/LANGUAGE.md) · [现行 OT](../OT/README.md) |
| 论文、查新及写作过程 | [早期论文和评阅](chronicle/05-paper/) · [历轮选题地图](studies/Weixiang-Publication-Map-R01-R26.pdf) · [第二版规划](plan/Weixiang-Paper-Plan-v2.pdf) · [查新报告](studies/Weixiang-Novelty-P01-P03.pdf) · [查新依据](novelty/) · [排版源文件](papers/source/) · [四篇论文与研究记录的对应](papers/records/source-map.csv) |

**读公式时请留意适用条件。** 82 组记录含 15 组通用或基础关系、12 组定义与指标、10 组直接推论、9 组具体实例或数值，以及 36 组项目推导候选。候选尚未逐项确认原创性。[统计口径](studies/formulas/Notes.txt)说明了收录和去重方法。规划中的 P 编号与后来的 OT 工作论文编号分开使用。

## 哪几步改变了研究方向

| 阶段 | 当时的问题 | 对照材料 |
| --- | --- | --- |
| 早期 | 只对每个元素规定允许的直接连接，能否阻止非法组合？ | [实验与复核](chronicle/02-lab/) · [从零开始的增长实验](chronicle/03-growth/) |
| 语言 0.1 | 能否按功能登记唯一实现，再从小程序回推规则？ | [语言、公式与原始议程](chronicle/04-language/) |
| 第 22 轮 | 正确接法能靠成组约束刻画吗？ | [研究 22](history/Weixiang-Research22.md) · [当时的 38 题复核](history/Weixiang-Agenda-R22.md) |
| 第 23 轮 | 新能力如何接入已有定义？ | [研究 23](history/Weixiang-Research23.md) · [议程更新](history/Weixiang-Agenda-R23.csv) |
| 第 24 轮 | 扩容会让原来等价的两条路径分开吗？ | [研究 24](history/Weixiang-Research24.md) · [议程更新](history/Weixiang-Agenda-R24.csv) |
| 第 25 轮 | 四种受限源语言能否生成相同源码？ | [转换条件与反例](history/Weixiang-Research25.md) · [转译器和实测输入](https://github.com/ZEW2006/OT/releases/download/ot-archive-r26/R25.zip) |
| 第 26 轮 | 中间值的存在、可替换性和旧输入隔离能否同时满足？ | [109 条检查记录](plan/tables/checks.csv) · [三线第三批验收](round26/audits/Weixiang-R26-Batch3-Audit/README.md) |

例如，三输入最浅与非表共有 300 条组合请求。只要求前级成为真祖先时，共用一张表最多可满足 140 条。增加指定的替换响应和旧输入隔离条件后，上限为 88 条。两种最优值对应的条件不同，不能把它们解释成语言版本升级前后的性能变化。[见 A 线证明](round26/A/phase3/REPORT.md)和[第三篇工作论文](../source/OT-03-Interfaces.md)。

## 第 26 轮三线

| 分工 | 三批报告与后续复核 |
| --- | --- |
| A · 底层数学与理论 | [第一批](round26/A/REPORT.md) · [第二批](round26/A/phase2/REPORT.md) · [第三批](round26/A/phase3/REPORT.md) · [功能身份](round26/A/phase3/IDENTITY.md) · [外部计算复核](round26/A/phase3/cli/acceptance.md) |
| B · 语言与编译器 | [第一批](round26/B/README.md) · [第二批](round26/B/second/README.md) · [第三批](round26/B/third/README.md) · [WX3.1 运行包](round26/B/third/release/WX3.1-tools.zip) · [独立复验](round26/B/third/cli/ASSESSMENT.md) |
| C · 应用与独立验证 | [第一批](round26/C/README.md) · [第二批](round26/C/batch2/README.md) · [第三批](round26/C/batch3/README.md) · [公开样例](round26/C/batch3/public/) · [公开维护校准](round26/C/batch3/maintenance/报告.md) · [准入进度](round26/C/batch3/AUTHOR-QUALIFICATION.md) |

A、B 各 32 条，C 共 45 条。故障、重做和异议都计入检查记录。[A、B 纪事与监督意见](round26/reviews-AB.csv)保留对应编号，[C 线争议](round26/C/batch3/ISSUES.md)另列。工具协助复核的范围见各份报告，不能等同期刊同行评议。

**C 线尚未正式开考。** 12 道题、36 个阶段、24 次变更均封存。正式作者、正式提交、完整链均为 0，成绩留空。公开资料仅含方法、公开样例、公开验证结果和进度。早期单变更留出题、后续变更、答案、判卷数据、登录信息和私人会话均未发布。公开对照尚不能证明 OT 能为真实作者节省多少工时。

## 下载、校验和复现

下载[仓库源码](https://github.com/ZEW2006/OT/archive/refs/heads/main.zip)后可离线阅读。HTML 文件下载后用浏览器打开。大体积代码和数据另存为 [53 个实验包](packages.md)，共约 349 MB。仓库源码包不含这些 Release 附件。下面的命令从仓库根目录运行，使用 Python 3.10 或更新版本。

~~~sh
python -B archive/check_files.py
python -B archive/journal/verify_journal.py
python -B archive/plan/verify.py
python -B archive/download.py
~~~

前三条可离线运行。规划复验会把压缩数表还原为本地的 `zeta.bin`。最后一条会把实验包下载到 `archive/downloads/` 并核对 SHA-256。只取某一轮可运行 `python -B archive/download.py R25.zip`。对已下载的完整目录可运行 `python -B archive/download.py --verify-only`。

旧报告引用的源码和原始路径按形成时的上下文阅读。部分相对路径指向对应实验包内部或未公开的本机记录。重复交接包按内容合并。第 26 轮公开副本已移除运行环境、服务通信和封存材料，原始记录里的哈希仍指向当时的版本。复验当前公开文件请使用[仓库档案清单](SHA256SUMS.txt)与[实验包清单](packages.sha256)。
