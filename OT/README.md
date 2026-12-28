# OT（Only towards）

OT 是本编程语言的现用名称。原名“唯向”，旧档案英文名 Weixiang。2026 年 12 月 29 日起，新写的语言说明、示例和本批论文统一使用 OT。历史名称用于原始记录定位。原版 0.1 的研究记录保持原名。

ot.py 基于 B 线第 26 轮第三批公开文本编译器，新增 .ot 文件和 ot(...) 声明。名称中的大小写按 Only towards 保留。命令名用小写。执行计划仍标识 WX3.1，JSON 源格式仍为 WX3，旧 .wx3 文件和 wx3(...) 头部继续可读。原有 .nand 文件属于更早的 0.1 语法，要用该版工具读取。语言命名不代表语义升级。

## 开始

使用 Python 3.10 或更高版本，在本目录运行，以下命令按 PowerShell 书写。

~~~powershell
python -B ot.py --version
python -B ot.py check examples/shared.ot
python -B ot.py truth examples/shared.ot
python -B ot.py run examples/shared.ot --data '{"a":true,"b":true,"c":false}'
python -B ot.py compile examples/shared.ot | Set-Content -Encoding utf8 plan.json
python -B ot.py replay examples/shared.ot --plan plan.json
python -B verify_ot.py
~~~

样例有三个布尔输入。第一项输出表示 a 和 b 同时成立，或 c 成立。第二项输出要求三者都成立。以上 run 的结果为 answer 真、extra 假。

~~~text
ot(a:bool,b:bool,c:bool)
let denied = nand(a,b)
let both = not(denied)
out answer = or(both,c)
out extra = and(both,c)
keep denied as denied -> answer barrier old(a,b) is nand(a,b) expect or(not($),c)
keep both as both -> answer barrier old(a,b) is and(a,b) expect or($,c)
keep both as both -> extra barrier old(a,b) is and(a,b) expect and($,c)
joint(denied,both) -> answer expect or($both,c)
~~~

每行一条声明。let 命名中间结果，out 声明输出，keep 规定替换某个值之后输出必须如何响应，joint 同时约束多个值。除声明头部外，类型、算子、强制替换和计划校验沿用 [编译规范](legacy/LANGUAGE.md) 与 [文本语法](legacy/text/README.md)。这些历史资料沿用原名。本目录只装配运行前端及其依赖。

## 两个同值程序

~~~powershell
python -B ot.py probe examples/alpha.ot --data '{"a":true}' --force '{"p":false,"q":true}'
python -B ot.py probe examples/beta.ot --data '{"a":true}' --force '{"p":false,"q":true}'
~~~

普通运行或只强制一个值时，二者给出相同响应。上面两条同时替换 p、q，第一条 answer 假，第二条 answer 真。这个示例定位了多接口合同的作用。

## 版本与边界

- examples 中 shared、alpha、beta、orders、nor 应通过检查。gamma 违反响应，delta 存在绕行，epsilon 的切口不起作用，zeta 缺少外层规格。失败样例用于检查诊断是否仍有效。
- legacy 保存原公开工具包的必要文件。旧格式继续可用。上游原始工具包 WX3.1-tools.zip 的 SHA-256 为 834e7ee3c8f166160354f584166bbaffbbd7a723b49fe3bd0e7b1ebc2f88c24e。
- 研究前端只处理受限布尔和定宽数据流。Python、JavaScript、C#、SQLite 导入仅支持既定子集。历史验收中 C# 的 lock、char、abstract 和 SQLite 的 isnull、notnull 存在误收，本次更名没有改动外部语言的识别规则。
- 论文中的无免费常量、三输入逐点最浅表等条件属于注明的数学模型。运行语言允许的类型和具体优化约束按相应版本的规范解释。
