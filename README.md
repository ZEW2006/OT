# OT · Only towards

**一个功能只登记一份定义。当编译器把它优化掉以后，调用者还能替换它吗？**

OT（原名「唯向」，Weixiang）是一门实验性编程语言。它把“输出值相同”和“指定中间结果可以被替换”分开检查。这个仓库包含可运行的语言原型、四篇中文工作论文和可复现的实验。

OT is an experimental dataflow language for checking whether intermediate results remain replaceable. The repository includes a Python implementation, four working papers in Chinese, and reproducible experiments.

## 研究档案

从最初构想到第 26 轮，按时间收录 **51 篇研究日记**，并列出公式依据、反例和三线复核。旧文献沿用唯向与 Weixiang。

[档案总目录](archive/README.md) · [日记 PDF](archive/journal/Weixiang-Journal-v1.pdf) · [38 项研究议程](archive/agenda.md) · [82 组公式与关系](archive/studies/formulas/Formulas.csv) · [53 个实验包](archive/packages.md)

## 三十秒试一下

在仓库根目录运行。语言原型只用 Python 3.10 以上版本的标准库。

~~~sh
python -B OT/ot.py --version
python -B OT/ot.py check OT/examples/shared.ot
python -B OT/ot.py truth OT/examples/shared.ot
~~~

下面是一份完整的 OT 程序。它给中间值 `both` 起名，并要求把它替换成任意值 `$` 后，输出仍然是 `or($,c)`。声明中的 `barrier` 还要求旧输入 a、b 到输出的所有路径都经过这个接口。

~~~text
ot(a:bool,b:bool,c:bool)
let both = and(a,b)
out answer = or(both,c)
keep both as both -> answer barrier old(a,b) is and(a,b) expect or($,c)
~~~

[语言使用说明](OT/README.md) · [完整的多输出示例](OT/examples/shared.ot) · [两个接口同时变化的例子 A](OT/examples/alpha.ot) · [例子 B](OT/examples/beta.ot)

## 工作论文

| 论文 | 研究问题 | 正文 | 复现 |
| --- | --- | --- | --- |
| 01　最浅与非规则表的等变选择 | 输入角色都相同时，能否只用结构选出一种最浅接法？ | [PDF](papers/OT-01-Symmetry.pdf) · [Markdown](source/OT-01-Symmetry.md) | [标签下界](replay/01/) |
| 02　从模式匹配到可替换接口的精确门深 | 匹配一个模式要几层？保留可替换的中间值又要几层？ | [PDF](papers/OT-02-Depth.pdf) · [Markdown](source/OT-02-Depth.md) | [门深公式](replay/02/) |
| 03　一张最浅规则表能保留多少个中间结果 | 300 条组合请求共用一张规则表时，最多能保住多少条？ | [PDF](papers/OT-03-Interfaces.pdf) · [Markdown](source/OT-03-Interfaces.md) | [规则表与证书](replay/03/) |
| 04　端口配对的查询复杂度 | 两个组件各自换名后，问几次才能确定组合结果属于哪一类？ | [PDF](papers/OT-04-Ports.pdf) · [Markdown](source/OT-04-Ports.md) | [配准枚举](replay/04/) |

第三篇最直接地回应了开头的问题。在限定的三输入与非模型中，一张逐点最浅规则表最多满足 140 条结构保留请求。若还要求替换后重现指定响应、禁止旧输入绕行，上限降至 88。两项最优值各有可行表，没有同一张表能同时达到它们。

## 复现

~~~sh
python -B OT/verify_ot.py
python -B verify.py
~~~

完整重建第四篇的四输入分布还需要 NumPy。若已安装，可直接运行最后一条。

~~~sh
python -m pip install numpy
python -B verify.py --full
~~~

- 第一篇从投影重建二至四输入的函数层次及交换障碍。
- 第二篇复核 358 个模式及其否定。一至四输入从零枚举，五输入读取归档深度表。
- 第三篇验证两张规则表、各目标可行见证和 888 种条件上界。
- 第四篇默认运行小规模证书与计数核对。完整模式重新枚举 15,872,256 个四输入有序类对。

## 版本与署名

现用名称为 OT（Only towards）。新文本使用 `.ot`，运行入口为 `OT/ot.py`。兼容旧版 `.wx3` 和 WX3.1 执行计划。运行语言与各论文采用的简化数学模型分别说明，不能将有限实验推及任意程序。

项目构想与研究问题由 **Z.EW** 提出。**ChatGPT** 整理研究记录、执笔本辑并协助编写复验程序。既有实验和核查有 Codex CLI、Kimi、Antigravity 等工具参与。这些论文为工作稿，未经期刊同行评议。欢迎在 Issues 中提供可复现的反例、相关文献和勘误。