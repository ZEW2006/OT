# 第 26 轮 A 线交付

从本线 A 根目录运行，Python 3.10 及以上，保留断言，不安装依赖。结果只在 R26-A。主表为 retain-table.csv，初版 table.csv 专供变体复算。不要把新表写回 0.1。

## 先看结果

- REPORT.md 给出三层量词、失败样例、五组三元上界和计费模型。Q05.md 与 q05/addendum.md 分列冻结和后验测试。
- result.json 按原模板另存，含主要证据的 SHA-256。agenda-A.csv 取 19 道本线原题、原说明和后续验收，主责与历史状态不动。
- cases.csv 主键 case 依次为外侧新输入 x、y、z，再按 F、G 递增。path 的三元数组为目标、左父、右父。edits 只列相对 0.1 真正改变的父对。H_min 与 H_max 给逐点最浅条件下目标深度，负例的见证门数为空。old_D 为旧非输入依赖闭包，required_union_lower 为保留要求下同时输出该集合的门数下界。见证内保留原图与直接父点分列。N1-N4.json 可先单独看。
- negative.json 逐项列 129 条排除。groups.csv 每目标一份最大值图，profiles.json 对每个可能的精确命中集合留一份图。conflicts 仅在单项可行者中取全部包含极小冲突。其余位置均以原表补全。
- retain-table.csv 和 retain-cases.csv 是完整表和逐链命中。gates.csv 为逐门真值。bound888.csv 为每个共享位置选择的放宽上界。cost.csv 对照门数。初表、joint-cases.csv、variants.json 和 patterns.csv 给出 243 种得分向量。
- q05/trials.csv 是冻结留出逐行结果，scores.json 含各删列的真实最小碰撞与同码错误下界。limits.json、stress.json、rational.json、extended.json 均单独计数。
- review 目录保留 desk 生成的公开提示、提交标识、UTC 时间、分页原文。各 A 编号下的两份 JSON 是从原始内容拼接或取出的实际答复。receipts.json 仅索引与核对原文，desk 状态以相邻 vault 的实时记录为准。

## 只读核验主证书

~~~powershell
python -B -X utf8 R26-A/verify.py
python -B -X utf8 R26-A/q05/check.py
python -B -X utf8 R26-A/agents/q05audit.py
python -B -X utf8 R26-A/reproduce.py
~~~

前三条无写入。最后一条在 R26-A 内临时副本执行全套计算并比较核心文件，退出时移除该次临时副本。无需网络、模型或调度任务。核验不引用外审等级。

## 按顺序重建

以下命令会在研究目录内重新生成相同数据。只核验时用上一节即可。旧版 boundary.py 仅在本线已复制的 replay25 内运行，未打开保存参数。

~~~powershell
python -B -X utf8 check.py
python -B -X utf8 verify_history.py
python -B -X utf8 R26-A/single.py
python -B -X utf8 R26-A/check_single.py
python -B -X utf8 R26-A/negative.py
python -B -X utf8 R26-A/groups.py
python -B -X utf8 R26-A/joint.py
python -B -X utf8 R26-A/retain.py
python -B -X utf8 R26-A/verify.py
python -B -X utf8 R26-A/details.py
python -B -X utf8 R26-A/cost.py
python -B -X utf8 R26-A/q05/study.py
python -B -X utf8 R26-A/q05/check.py
python -B -X utf8 R26-A/q05/limits.py
python -B -X utf8 R26-A/q05/structured.py
python -B -X utf8 R26-A/q05/extended.py
python -B -X utf8 R26-A/agents/q05audit.py
python -B -X utf8 R26-A/replay25/boundary.py
python -B -X utf8 verify_bridge.py
~~~

## 子任务与纠偏

| 子任务 | 原始交卷及失败记录 | 本机验收 |
|---|---|---|
| proof 方法 | agents/proof.txt，提出前沿搜索和放宽上界 | groups.py 与 verify.py 双向对照，保留自配放宽会过估的五例 |
| q05 契约与实现 | q05/freeze.md、study.py、check.py、agents/q05-*.txt。子任务写入被拒后通过消息交接 | 主会话落盘、复跑，q05/replay.txt |
| common 共表 | common.py、agents/common.txt、agents/bound.py、agents/variant-tail.txt。成对检查未能排除 145 | common.log、agents/bound.log、joint.log、verify.log，另构造不丢旧命中的新表 |
| q05audit 独立复算 | agents/q05audit.txt、agents/q05audit.py | agents/q05audit.log，覆盖全新混合码、单点和反序边界 |

只读方案与内存程序经协作消息交卷，由主会话存档。没有递归派发、调用其他服务、改动原表或启用钩子。无自动聊天抄录。agents/checker-01.* 与 checker.diff 记录了核查器字段修复，agents/extended-01.* 记录补验程序首次漏载辅助函数，修复只增加编码函数依赖。其他记录故障与恢复见 operations.md。监督黄灯只由规定的同题绿灯复审解除。
