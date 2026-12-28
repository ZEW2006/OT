# 第 26 轮 B 第三批 P0-3　受限转译与原生交叉验收

## 结论与边界

在三项公开任务上，Python、JavaScript、C#、SQLite 各一份源码，全部从文本解析出局部绑定、条件分支和多个具名输出。每组的四份源经转译得到相同的 WX3 JSON，编译后的规范计划按排序键紧凑 JSON 逐字节相同。12 份源共 192 行，核对 640 个输出值以及 192 个具名保留点值。宿主输出逐项匹配独立参考，WX3 又逐行匹配各宿主的实际输出和独立的保留点公式。宿主没有额外返回内部局部量，不能把保留点的比较计成宿主新增输出。

| 任务 | 输入及共享量 | 各宿主枚举行 | 每行输出数 | WX3 NAND 门 / 深度 / 寄存器位 |
| --- | --- | ---: | ---: | ---: |
| N3 | a,b,c 布尔，共用 both | 8 | 2 | 7 / 5 / 11 |
| N4 | a,b,c 布尔，共用 denied | 8 | 2 | 9 / 6 / 13 |
| stock | 两个 u2 件数和布尔发货标志，共用 u3 总数 | 32 | 4 | 44 / 17 / 54 |

输入列表第一项占最低位。N3 和 N4 的两个最终输出逐行相同。主输出 answer 均为 248。N3 保留 136，N4 保留 119，分别对 answer 要求 barrier、对 fallback 要求 response，合同身份和实现身份均不同。两例各只有一个共享的逻辑保留点，跨两个输出声明。此处门数包含两个输出和保留点接线，未求全局最优，不能直接同旧版单输出表比较。

stock 把两份 0 至 3 件的库存按每箱 4 件合并。load 按发货标志返回总件数或 0，ready 判断能否发出一整箱，full 读取总数的第 2 位，loose 由显式掩码算出零散件数。total 对 load 有 effect 承诺。独立参考用 divmod 计算箱数和余量。

## 如何复核

工作目录为 `R26-B/third/front`，保留 Python 断言。Windows 上需要 Python、Node.js 和本机 .NET Framework64 的 csc.exe。SQLite 使用 Python 标准库内存连接。

```powershell
python -B -X utf8 tests/run.py
```

该命令执行下列四项，将各命令的 stdout、stderr、退出码、源及测试摘要保存到 `evidence/commands.json`。四项末次均退出 0。

```powershell
python -B -X utf8 tests/native.py
python -B -X utf8 tests/check_front.py
python -B -X utf8 tests/cli.py
python -B -X utf8 tests/vm_cross.py
```

1. 原生测试只执行人工核对并在脚本中逐件固定 SHA-256 的 12 份样例文本。源变化即拒绝，元数据不进入宿主执行。Python 3.13.17、Node v24.15.0、C# 编译器 14.8.10001.0 和 SQLite 3.50.4 均已实际运行。C# 编译和程序执行分开记录退出码。SQLite 在当前进程执行并按行记录，未虚构独立进程退出码。临时文件限本目录内。
2. `evidence/native/report.json` 列出主机与程序。各 `任务-语言.json` 是该主机的输出，`任务-reference.json` 是独立参考，`任务.json` 是四主机逐项吻合后的带输入行。SQLite 布尔列必须先验证为整数 0 或 1 才转成布尔。其他输出逐一核对实际对象类型、名称、顺序、值。N3 和 N4 采用独立行号表作参考。
3. 前端及变形测试 123 项通过。覆盖坏语法、参数或输出换序、类型、掩码、位号、重复项、旧绑定、错误 meaning 及换运算符后无承诺的实际语义变化。`evidence/translation.json` 保存逐项结果。命令行另测 12 份源的完整序列化以及重复 JSON 键拒绝，见 `evidence/cli.json`。
4. `tests/vm_cross.py` 直接读取各语言原始输出，自行重建输入，调用上级的 wx3.py，检验 plan 的序列化、restore、运行值、类型和顺序。另做 12 次局部改名、12 次对调操作数、12 次增加局部别名或 CTE，规范计划和全域结果不变。u2、u3、u4 共 336 行额外检查进位、饱和、掩码及支持范围内的加宽。负数、上界外首值、True、1.0 与 None 各在三种宽度拒绝，共 15 项。新变形和边界只作解析或 WX3 执行，对照原样例输出或数学公式，未将其作为新宿主执行样本。对应实现摘要和数据保存在 `evidence/vm-cross.json`。

## 首稿与纠正

原生首稿通过，原始运行概要见 `evidence/draft/native-report-01.json`。后续显式保留了每次主机调用的退出码。前端首稿在 123 项中漏拒 1 项。SQLite 的 `: a AS a` 被分词后误认成 `:a AS a`。词法器现明确禁止冒号与参数名之间出现空白。首稿、失败日志、逐项记录分别是 `evidence/draft/translate-01.py`、`evidence/draft/check-front-01.log`、`evidence/draft/translation-01.json`。复跑记录见 `evidence/translation.json`。首稿文件仅用于追溯。

## 冻结范围

对外可复核输入仅需 `translate.py`、`README.md` 与 `public/`。这些文件不引用本地历史、观测结果或参考答案。元数据提供类型、顺序和保留要求，前端独立枚举验证绑定含义。路径、影响、完整响应和屏障的判定由 WX3 完成。测试与答案放在 `tests/` 和 `evidence/`，本说明包含数值，也不进入上述输入集合。纯表达式分支只检验值语义，不承诺惰性求值或副作用顺序。这是三组公开有限程序的自验，未覆盖通用语言、未知程序原生执行、独立作者或留出评测。

## 补验 WX3 候选 48436c35

前端及 15 件公开输入和使用说明的摘要均与首版记录相同。本次只重跑 WX3 交叉验证，读取首轮实际主机逐行结果。原生证据目录 19 个文件在本次运行前后摘要完全一致。首版 9e456736 的交叉数据、日志和总命令保存在 `evidence/wx3-9e456736/`。候选使用 `evidence/wx3-48436c35/`，记录命令、输入摘要、逐组结果、差异及合同计算的复核。两条命令均退出 0。

```powershell
python -B -X utf8 tests/candidate.py
python -B -X utf8 tests/compare_contracts.py
```

12 程序的 192 行共 640 个具名输出仍与原生结果一致，保留点值同样逐行匹配。改名、对调操作数、增加局部别名或 CTE 各 12 项均保持新候选内的规范计划和运行结果。额外整数 336 行和 15 项拒绝全部通过。两版的行为标识、轨迹与原有费用项保持一致。新候选另外记录跨输出共享的门数，N3、N4、stock 依次为 3、3、14。

12 份程序的合同标识、实现标识及计划摘要均发生变化。使用新候选的同一组合同资料按两版计算规则复算，首版用版本、行为标识和合同列表，新候选再加入联合合同列表。本组的联合合同列表均为空数组。两种算法的结果逐项重现了两版保存的 12 对合同标识，详见 `contracts.json`。不得跨版复用计划摘要或依据旧合同标识直接命中新版缓存。

冻结前端的完整文件集合共 17 件。收取 `translate.py`、`README.md` 和 `public/n3`、`public/n4`、`public/stock` 三个目录内各自的 `meta.json`、`program.py`、`program.js`、`program.cs`、`program.sql`。文件名及摘要见本次 `command.json` 的 inputs 对象。编译运行另取上级 `wx3.py`，前端单独产生 JSON 无需该文件。自验材料仍独立保管。
