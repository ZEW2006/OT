# 离线复跑与证据索引

本文记录历史工作副本的核验过程。其中涉及本机台账、原工作树和权限测试的命令仅用于说明核验方法。公开包仅提供公开实验组件，无法独立运行全工作树命令。

原工作目录 .\WX26\C。脚本要求 Python 3.10 以上及断言；本次使用 Python 3.13.17，合成权限验证用 Node 24.15.0，重建搜索另需 64 位 Windows 自带 .NET Framework 编译器。均用同一份 WX26 副本。复跑不调用外部模型，也不向任何作者发题。

## 核验交付

~~~powershell
python -B -X utf8 R26-C/batch3/verify3.py
python -B -X utf8 R26-C/batch3/witness.py
python -B -X utf8 ../desk.py C verify
python -B -X utf8 ../desk.py C status
python -B -X utf8 ../desk.py C gate
~~~

首条核 773 项、历史、54 个冻结摘要、B 压缩及依赖、38 题与七项责任、18,000 个替换观测、自由联合界、公开诊断及负例、存档与控制结果。结果文件按 shared/result-template.json 另存。第二条另核 299 个目标的 8,932 份已存图，遍历每条门的所有输入行，重算三个固定改接。最少性另依赖资源组的完备性论证，不能单从存在一张图推出下界。

以最新导出的目录名替换下面最后一项。不要添加路径分隔符。

~~~powershell
python -B -X utf8 R26-C/batch3/ledger_check.py C-数字
~~~

按事件逐项重算本机证据与导出摘要、角色回执的分块原文、请求绑定、既往公开摘要及纠偏对象。早于请求落地的中途导出可能暂不满足该复核脚本的完整性要求。C014 的快照与保留的读卷器第一版核，后续用新路径。C028 起全部新证据与回执在 batch3，未改旧记录。服务签发与模型正确性不由该脚本证明。

## 分组复验

| 分组 | 运行方式与适用范围 |
|---|---|
| B 冻结对象 | stage_frozen.py 验证；frozen_regression.py 核对随包命令的退出记录。冻结 ZIP 及依赖在 frozen，带写入的 B 自验在副本 regression，不能用 --run 覆盖旧副本 |
| C-1、C-2 | chain/rerun.py 完整复验。audit3/replay.py 另核独立父表反算、五元索引及合成权限 |
| C-3、C-5 | menu/run.py 与 moremenu/run.py，--verify-only 只核既存证据。二者均有预先枚举与接口实测两层 |
| C-4 | registration/rerun.py，冻结登记与第二批扩展分开。q04more 有追踪许可与收费的增补记录 |
| C-6 | maintenance/rerun.py，功能重算须逐字节相符，计时新增独立编号。公开场景见 public/author，非私题 |
| 七条政策 | 在 value 内依次运行 lock.py、experiment.py、compensation.py、analyse.py、cost.py。后者会计时。在 audit3/value 运行 compute.py、compare_value.py 对照逐行结果 |
| 唯一性与代价 | resource/run.py、resource/bounds.py，完整层搜索、反插检查与联合界按资源报告执行；witness.py 为轻量独立核图 |
| 性能 | timing/history.py、run.py、analyse.py、audit.py。按原批次重放核对；本机实时波动不作字节相等要求 |
| Q30 | diagnosis/run.py 与 diagnosis/extend.py。原始响应和工具时间在 public/xor，独立拟题时耗另列 |
| 作者入口 | access/admission.py、access/contract.py 仅模拟入口与受限代理，oscheck/verify.py 只读复核失败日志。不要把这些命令当作正式作者资格通过。 |

表内相对路径从本文件所在目录起算，除非另注，仍在 C 根执行 python -B -X utf8 R26-C/batch3/文件名。可选 verify3.py --full 会追加重跑多组计算，包括在维护副本新增计时。各组实际首轮、修订、预锁与复跑证明见其本地报告。首轮总核验尚无 agenda38.csv 且未提供生成参数而中止，保留 verify3-first.py、verify-first.log；--agenda 只负责生成议程，--lock 仅初次冻结，默认只比对。