# OT · Only towards

**能否从计算能力本身的性质推导出它们之间的连接规则，让每个功能都有确定的位置，最终只有一种合法实现？**

OT（Only towards，原名「唯向」，Weixiang）是一门实验性编程语言。同一件事可以有许多种写法。程序越写越大，重复实现和交错的依赖也越来越难理清。OT 想探索，能否让语言本身约束程序的构造，从源头减少这类混乱。

> 一个功能只能以一种方式实现。一个单位只能存在于固定位置
>
> —— Z.EW，[最初的设计讨论](archive/chronicle/Conversation-Excerpts.md)

OT explores whether the properties of computational building blocks can determine how they connect and, ultimately, leave just one valid implementation for a given function. The project includes a working prototype, five working papers in Chinese, and reproducible experiments.

[试用语言原型](#三十秒试一下) · [研究档案](archive/README.md) · [38 项研究议程](archive/agenda.md) · [工作论文](#工作论文)

## 从三个点说起

假设从 A 到 C 可以直达，也可以经过 B。两条路得到的结果相同，语言应该允许哪一条？最初的讨论考虑过只留最短路。可要是两条路同样短，凭什么选其中一条？

Z.EW 后来更倾向于**先规定每个点能和哪些点直接相连，让不合规则的接法在写程序时就选不到**。这里的点代表可复用的计算能力。不同能力可以有不同的连接对象和数量。

例如，加法的结果能不能直接送进积分？在 OT 研究过的一种[积分接口模型](archive/round26/A/phase3/IDENTITY.md)里，积分需要一个函数。两个数相加得到的数，必须先显式地转成常值函数并说明定义域。两个函数相加得到的函数，则要检查量纲、变量和定义域。即使都叫“加法”，能否接上下一步也有可检验的依据。

## OT 的研究主线

1. **识别功能。** 怎样判断两段程序做的是同一件事？输入的角色、输出的值、中间步骤，哪些属于功能本身？
2. **发现连接规律。** 哪些能力是基本单位，哪些可以由其他能力组合出来？能否从它们的共同性质推导出允许的直接连接？
3. **让违规结构无法构造。** 程序只写了一半时，能否判断哪些选择会走进死路，让编辑器只提供能完成目标的下一步？
4. **检验唯一性。** 如果每一步都合法，完整程序还会有多少种接法？当多种接法同样简洁时，什么条件能让选择自然地只剩一种？
5. **容纳新能力。** 当一种全新的能力加入时，怎样确定它的位置和连接范围，同时让已有程序继续成立？

## 目前走到了哪一步

早期的唯向 0.1 已能在有限布尔模型中，为每个功能选定一份生效定义。第 25 轮验证了[四种源语言的受限程序如何转成同一份规范源码](archive/history/Weixiang-Research25.md)。

**从多个候选中选定一个，和证明符合条件的候选只有一个，仍有距离。** [第一篇论文](source/OT-01-Symmetry.md)给出了一个障碍。在文中的最浅与非门模型里，如果两个输入没有可区分的角色，交换它们可能保持目标功能不变，却把所有候选接法两两互换。这时，单靠现有的结构信息无法始终选出一个尊重这种对称性的实现。哪些额外条件能从功能本身得到，仍是开放问题。

第 26 轮又回到了 A、B、C 的例子。如果调用者需要单独替换 B，编译器把路径缩成 A 直达 C 以后，程序还算实现了同一个功能吗？这个实验用来检验“同一个功能”的含义。当前原型允许调用者用 `keep` 明确声明替换 B 后，C 应该怎样响应。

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
| 05　观察、替代与信息缺口 | 对 31 项候选怎样区分可替代与可恢复？何时还差一位信息？ | [PDF](papers/OT-05-Observations.pdf) · [Markdown](source/OT-05-Observations.md) | [程序与审查记录](replay/05/) · [完整包](replay/05/OT-05.zip) |

第三篇量化了保留中间步骤的代价。在限定的三输入与非模型中，300 条组合请求共用一张逐点最浅规则表时，最多满足 140 条结构保留请求。若还要求替换后重现指定响应、禁止旧输入绕行，上限降至 88。两项最优值各有可行表，没有同一张表能同时达到它们。

## 复现

~~~sh
python -B OT/verify_ot.py
python -B verify.py
python -B replay/05/verify.py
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
- 第五篇使用单独的复验入口，在临时目录重建 31 个有限规格，核查分划与接线，并检查两种补充一位信息的恢复方案。

## 版本与署名

现用名称为 OT（Only towards）。新文本使用 `.ot`，运行入口为 `OT/ot.py`。兼容旧版 `.wx3` 和 WX3.1 执行计划。运行语言与各论文采用的简化数学模型分别说明，不能将有限实验推及任意程序。

项目构想与研究问题由 **Z.EW** 提出。**ChatGPT** 整理研究记录、执笔本辑并协助编写复验程序。既有实验和核查有 Codex CLI、Kimi、Antigravity 等工具参与。这些论文为工作稿，未经期刊同行评议。欢迎在 Issues 中提供可复现的反例、相关文献和勘误。
