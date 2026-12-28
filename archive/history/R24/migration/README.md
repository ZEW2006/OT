# 33 · 四输入源码的版本化回放与双向迁移

在唯向 0.1 与实验候选 112 之间迁移。保留旧语法、四输入角色、原始 UTF-8 文本、真值行为和所用规则表的指纹。原版规则表只读。迁移生成新存档，回迁时可以取回源文件的字节，包括原有注释、局部变量名和 CRLF。

## 从四选一开始

使用 Python 3.10+ 标准库。保留与 migration 并排的 baseline/original/language 目录，进入 migration，在尚无这些输出文件的目录中运行。已存在的输出不会被覆盖。

~~~powershell
python -B -X utf8 migrate.py synth --version 0.1 --target 278 --out old.nand
python -B -X utf8 migrate.py save old.nand --version 0.1 --target 278 --bind 左上 右上 左下 右下 --out old.json
python -B -X utf8 migrate.py replay old.json --version 0.1 --word 1000
python -B -X utf8 migrate.py migrate old.json --to 112 --out new.json
python -B -X utf8 migrate.py replay new.json --version 112 --word 1000 --bind 左上 右上 左下 右下
python -B -X utf8 migrate.py export new.json --out new.nand
python -B -X utf8 migrate.py migrate new.json --to 0.1 --out back.json
python -B -X utf8 migrate.py export back.json --out back.nand
python -B -X utf8 verify.py
~~~

功能 278 在两版均为 5 层，20 门变为 19 门。位串按 x、y、z、u 从左向右填写。真值串的第 i 位表示第 i 行，i 从 0 开始，等于 x + 2y + 4z + 8u。1000 对应第 1 行。输入角色严格按这四个端口的顺序声明。

命令可用 - 从标准输入读取文件。省略 --out 时输出到标准输出。保存时必须指定版本、目标和四个不同角色。回放可额外检查调用者期望的版本和角色。版本不符时回放会拒绝，只有显式 migrate 才会切换。错误返回非零状态。代码只读取 NAND 文本，未将其作为 Python 代码执行。

## API

从实验根目录可用下列写法。

~~~python
from migration import migrate as m

roles = ["左上", "右上", "左下", "右下"]
src = m.synth("0.1", 278)
first = m.save("0.1", src, roles, target=278)
second = m.migrate(first, "112")
assert m.replay(second, "1000", version="112", bindings=roles)["output"] == 1
assert m.replay(m.migrate(second, "0.1"))["source"] == src
~~~

Python 构造器若未提供 target，会按明确的版本从已通过编译的源码推导唯一目标，存档里始终保存显式目标。m.loads 读取 JSON 时拒绝重复字段；m.encoded 序列化。m.Refusal 继承 ValueError，code 给出错误类型。

## 版本契约

版本均为字符串。启动时固定核对 engine.py、syntax.py、depth5.py、data/canon4.bin 的字节摘要。载入字节已核验的原版语法分析器，按只读表建立运行快照。候选 112 仅改变以下三个四输入目标的父对，再按深度重算每项展开门数。每个父对都核对编号顺序、真值和最小深度。没有重写原表。

| 目标 | 0.1 | 112 |
|---:|---|---|
| 15 | 65520、65535 | 65520、65520 |
| 4369 | 61166、65535 | 61166、61166 |
| 65263 | 4080、61713 | 4080、4369 |

存档的 origin 为原始版本，active 为本次选择的版本。每版保存自己的源码、规则表摘要、输入绑定摘要和源码摘要。回放时连同未激活版本逐个检查，验证声明端口、行序和角色，独立计算 16 行真值并按目标编号核验。输入必须遵循原版正规语法，非原始版本还须与生成的规范字节相同。所有迁移在返回副本前验证；失败不改传入记录。回迁恢复原文，仍保留候选源码以便再次重放。摘要用于发现不一致，无法认证可同时改写全部字段与摘要的第三方。若 65,268 份两版共享同一规范源码，仅凭裸文本不能追溯创作时的版本，故必须显式指定。相同角色若在外部更换含义，本程序无法自动发现。

## 实测

- 完整比较 65,536 份四输入规范源码，并用规则变更位置向下游传播独立核对。268 份变化，其中 217 份少一门、1 份少两门、50 份门数相同但接法不同。因此门数相同不能替代兼容性检查。
- 268 个目标从 0.1 到 112 再回 0.1，反向也各做一次。每个目标有 16 种输入，共 4,288 个不同目标与输入组合。两种起点各检查原档、迁移档和回迁档，合计 1,608 份记录状态、25,728 行比对，行为差异为零。用错版本直接解释源码，两个方向均按预期拒绝全部 268 份。
- 全表逐目标统计去重门数总和从 784,521 降至 784,302，展开门数总和从 833,529 升至 833,889。目标 65263 单独从 11 门减到 10 门，61713 始终 5 门。两者共享的门从 5 个降到 3 个，合并后反而由 11 门升至 12 门，联算 16 行行为不变。此处按功能编号合并图，不改变原版单输出接口。
- 额外验证 48 项拒绝用例和 9 条 CLI 调用，覆盖损坏记录、重复 JSON 键、错误版本和声明、位序、角色、过期内部源码、错表、非法输入、禁止覆盖文件及原文本回迁。

affected.csv 按目标编号列出门数、深度、触及的改动位置和两份规范源码的 SHA-256。result.json 给出汇总、错例首拒原因和多输出反例。verify.py 默认重新计算并核对结果，--record 只更新本目录这两份报告。验收调用原版 0.1 编译与执行，同时使用独立的逐门模拟器核对两版规范源码。

## 边界

固定四输入纯布尔单输出，规则版本只有上表两种。程序不推测缺失的历史版本，不支持跨输入数、跨状态、跨权限或未定义规则表的迁移。存档须和已固定的旧环境一起保留，不能仅凭摘要重建缺失文件。
