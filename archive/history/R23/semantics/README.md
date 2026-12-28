# 36 · 同样的数值能否复用同一实现？

结论限定在这个有限解释器。**约分要保留原定义域和约定的扣费，内联要保住求值次数，缓存可以复用纯算术结果，但要逐次执行可观察的调用效果。** 三种保留上述性质的改写各通过 630 条检查。六种有意破坏契约的对照均找到了区别。没有修改唯向 0.1。

## 复跑

在本目录运行，Python 3.10 及以上，无第三方依赖。命令只读取文件，结果输出到终端。

~~~powershell
python -B -X utf8 verify.py
python -B -X utf8 semantics.py run fraction --x 1 --budget 5 --tail recover
python -B -X utf8 semantics.py run cancel_unsafe --x 1 --budget 5 --tail recover
python -B -X utf8 semantics.py compare repeat cache_unsafe
python -B -X utf8 semantics.py report
~~~

将本目录或父目录加入 Python 模块搜索路径后，均可用以下接口。

~~~python
from semantics import run, compare
print(run("fraction", x=1, budget=5, state=0, tail="recover"))
print(compare("fraction", "cancel_unsafe"))
~~~

run 以 JSON 可表示的字典返回完整端点。无效请求抛出 ValueError，CLI 对此返回退出码 2。合法计算遇到 DIV_ZERO 或 BUDGET 时返回观测记录，命令本身正常完成。负分数参数可写作 `--x=-1/2`。compare 检查两段程序并返回 equivalent、checked、mismatches、first 和各字段差异计数。单条记录可在多个字段上不同。

## 先规定外部能看到什么

每次调用有新鲜的空日志和空缓存。输入是有限集合中的精确有理数。按声明次序为 0、1、−1、1/2、−1/2、2、−2，初始状态为 0 或 1，预算为整数 0 至 8。字符串形式的分数按有理数归一化。每个上下文只执行一个程序和一个后续动作，共 7 × 2 × 9 × 5 = 630 种。端点保留五个字段。

| 字段 | 意义 |
|---|---|
| value | 约成最简分数的字符串，失败为 null |
| error | 成功为 null，除零为 DIV_ZERO，预算不足为 BUDGET |
| state | 非负整数计数器，错误时保留已经发生的变化 |
| log | 按发生次序记录的访问、提交、恢复事件 |
| remaining | 未用的逻辑预算，失败也结算已扣步骤 |

每个计费步骤在执行前先尝试扣一单位。没有余额则立刻返回 BUDGET。恰好扣完仍执行本步，包括可能的除零。求值顺序从左到右，首错停止，不回滚。成本为源程序约定的逻辑步数，不衡量 CPU 时间。变量绑定与读取免费。

后续动作使用上一步的真实结果、状态和剩余额度。

| 动作 | 执行语义 |
|---|---|
| observe | 原样观察，免费 |
| commit | 成功时扣 1、状态加 1、写入结果日志，返回原值 |
| recover | 只捕获 DIV_ZERO，扣 1、状态加 10、写恢复日志、返回 −1。其余情况原样传播 |
| invert | 成功时扣 1，再求倒数，可能新产生 DIV_ZERO |
| read_state | 成功时扣 1，返回当前计数器 |

若后续动作不捕获先前错误，则原错误直接传播，不额外扣费。若捕获后的恢复步骤缺少余额，最终返回 BUDGET。x=1 时，原式以 4 单位预算运行能到达除零，随后若要求 recover，4 单位只能得到 BUDGET，5 单位则恢复为 −1，留下状态 10 和恢复日志。未守住定义域的约分会直接给出 2，完全绕开恢复分支。

## 程序与最小区别见证

fraction 依次计算 x²、减 1、分母 x−1 和除法，共 4 步。安全约分仍扣 4 步并检查 x=1。cancel_unsafe 保留扣费，漏掉定义域检查。cancel_fast 保留定义域检查，只扣 1 步。它隔离了资源结果变化。

visit 先扣 1、状态加 1 并记录访问，再扣 1 求 1/x。call 对一次 visit 的值求双倍，最后的加法扣 1。inline_safe 先存一次实参。inline_unsafe 把实参表达式复制两次，改变求值次数。repeat 本来就要求调用两次再相加。cache_safe 用只在本次运行内有效的字典缓存倒数，每次调用仍进行扣费、计数和记录。cache_unsafe 第二次只扣费并取回首次结果，漏掉计数和日志。cache_drop_log 仅漏掉第二条日志。

首差按预算从小到大、动作按上表次序、状态从 0 到 1、输入按前述顺序，穷举取第一例。下表各首例均从状态 0 开始，直接 observe。这里的最小仅指上述排序下的首例。

| 原式 | 替换 | 差异 / 630 | 首例 x，预算 | 可见差异 |
|---|---|---:|---|---|
| fraction | cancel_safe | 0 | 无 | 均相同 |
| fraction | cancel_unsafe | 50 | 1，4 | 除零变成 2 |
| fraction | cancel_fast | 522 | 0，1 | 超预算变成 1 |
| call | inline_safe | 0 | 无 | 均相同 |
| call | inline_unsafe | 360 | 1，3 | 返回 2 变成第二次访问后超预算 |
| repeat | cache_safe | 0 | 无 | 均相同 |
| repeat | cache_unsafe | 360 | 1，3 | 同样超预算，计数和日志不同 |
| repeat | cache_drop_log | 360 | 1，3 | 只少一条日志 |
| empty | two_nops | 588 | 0，0 | 空程序直接返回 0，两次空操作先超预算 |

另一个易复现实例是 x=1、预算 6、状态 0。repeat 与 cache_unsafe 主体均返回 2，随后用 read_state 读取状态却分别得到 2 和 1。empty 与 two_nops 以预算 2 开始，单看返回值相同。再接 commit，前者可提交，后者预算不足。

## 独立核验与边界

verify.py 通过固定事件发生时刻、直接有理数公式和预算截断生成期望值，不调用被测程序的求值器生成预期。它对照 13 × 630 = 8,190 个端点，复核全部 78 个无序程序对、报告计数、首差及 CLI。results.json 保留全部预设对照结果，verified.txt 保留实跑输出。可用其中四条孤立见证核对，error、remaining、state、log 各有一对端点只在该字段不同。这个事实针对单条记录，不能推出最短契约编码。

这里还能说明为什么裸端点相同足够。后续动作是端点到端点的确定函数，仅使用这五项信息，不读取程序身份、缓存内容或环境时间。同一端点经过同一动作，结果仍相同。逐步归纳可推广到这些动作组成的任意有限序列。反向取 observe 即可。全部 78 对的裸端点比较和五种后续动作比较完全一致。其中 inline_unsafe 恰好与 repeat 等价，因为 repeat 的原始要求就是访问两次。变换是否安全取决于正在替换的对象。

该结论不覆盖跨调用缓存、外部 I/O、并发、实际内存开销、权限切换或任意新原语。第 04 题若接入新能力，可用这些记录逐项回放旧能力，仍须另外确认接口声明与新增能力的权限。
