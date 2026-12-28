# 唯向研究 22 · 一次返回和位与进位

这项实验沿用唯向 0.1 的单输出定义，按功能编号合并多张依赖图。原版编译器和语法保持不动。运行时每次新建值表，所有输出读同一份中间结果。

## 快速试用

需要 Python 3.10 以上和同级目录 `../original/language/` 的原版引擎与数据。请在本目录的 PowerShell 中运行。

~~~powershell
python -B -X utf8 joint.py plan full.json | python -B -X utf8 joint.py run - 110 --order xyz --expect full.json
python -B -X utf8 joint.py plan full.json | python -B -X utf8 joint.py trace - 110
python -B -X utf8 joint.py plan half.json | python -B -X utf8 joint.py truth -
python -B -X utf8 run_tests.py
~~~

第一条输出 `{"carry":1,"sum":0}`，表示 1 加 1 加 0 的二进制结果为 10。第二条记录实际执行的每个 NAND 及其父点和取值。第三条展示半加器的四行结果。第四条以 JSON 输出完整测试记录，留存结果见 `results.json`。

## 复用规则和测量

| 功能 | 各自用门 | 共享门编号 | 每次实际调用 | 逐行一致 |
|---|---:|---|---:|---:|
| 半加器 | 5 + 2 | 无 | 7 | 4 / 4 |
| 全加器 | 12 + 6 | 119 | 17 | 8 / 8 |

半加器与原版 xor.nand、引擎生成的 8 号与门程序对照。全加器与原版 sum.nand、majority.nand 对照。逐行另用整数加法计算期望值。测试独立计数运行和跟踪两条路径的 NAND 函数调用，并检查轨迹中每个门的值。全加器两条支路共享的 119 号门为 nand(x,y)，每次输入只执行一次。调用数只计信号求值，不计图构造和校验时间。此处未尝试重选父对，也没有证明门数全局最少。

二输入另查全部 256 个有序输出对的 1,024 行，包括同编号的两个别名。对一至四输入，每种输入数各建一张包含该规模全部功能的图，核验 1,050,696 个输出位。这覆盖全部目标，未遍历所有输出子集。五输入用 8 个目标联算，核验 256 个输出位。37 项 Python 反例和 6 项命令行反例均按预期拒绝。

## 接口和边界

~~~python
import joint
spec = {"n":3, "outputs":{"和位":150, "进位":232}}
p = joint.plan(**spec)
print(joint.run(p, "110", expected=spec))
print(joint.trace(p, "110")["events"])
~~~

- `plan` 返回 n、outputs 和 nodes。每个节点为 [功能编号, 左父编号, 右父编号]。按目标编号由小到大合并原图，先出现的节点保留原位置。交换声明次序不影响计划。标签使用 NFKC 规范形式的标识符，可以用中文。多个名称可以读取同一个功能。
- `verify`、`run` 和 `trace` 按原版重新构造并核对规范计划，拒绝额外字段、越界编号、布尔或浮点数冒充整数、重复门和错误父对。命令行读取 JSON 时检查每层的重复键。若直接传入 Python 字典，构造字典时已折叠的重复键无法恢复。
- 输入按 x、y、z、u、v 声明顺序，从左到右给位。编号以 x 为最低位。裸位串本身不记录作者原先的顺序，调用方声明 `--order` 即可检查顺序。输出名调换后可能仍是另一张合法计划。如需防止名称与功能一同被换掉，提供来自独立可信来源的 `--expect` 规格，或在 Python 中传入 `expected`。
- CLI 的 plan 读取规格，check、run、trace、truth 读取计划。文件名 `-` 读取标准输入。数据错误时以非零状态退出，错误 JSON 写入标准错误。
