# 命令与证据顺序

以下在 B 根执行。初版使用当时的脚本名，输出名称只用于记录原命令。复跑请给重定向目标另取新名，以免覆盖原件。源码、样本和基准工具均用脚本内目录定位。未在外部工作区写文件。

## 先行和联测

```powershell
python -B -X utf8 R26-B/third/cost/bench.py --old-only > R26-B/third/cost/old-first.json 2> R26-B/third/cost/old-first.stderr
python -B -X utf8 R26-B/third/cost/bench.py > R26-B/third/cost/bench1.json 2> R26-B/third/cost/bench1.stderr
python -B -X utf8 R26-B/third/cost/maintenance.py > R26-B/third/cost/maintenance1.json 2> R26-B/third/cost/maintenance1.stderr
python -B -X utf8 R26-B/third/cost/report.py R26-B/third/cost/bench1.json R26-B/third/cost/maintenance1.json > R26-B/third/cost/tables1.md 2> R26-B/third/cost/tables1.stderr
Get-Content -Raw -Encoding utf8 R26-B/third/cost/collector-input.json | python -B -X utf8 R26-B/third/cost/collect.py > R26-B/third/cost/collector-result.json 2> R26-B/third/cost/collector.stderr
python -B -X utf8 R26-B/third/cost/verify.py > R26-B/third/cost/verify1.log 2> R26-B/third/cost/verify1.stderr
```

上述命令在原测中均返回 0，标准错误为空。old-first.json 只含原版三模式 24 格，首稿为 bench-first.py、timing-first.py。联测前读到 WX3 的切点按别名排序，遂按名核对切点并继续单独检查最终输出顺序。联测前又分开热执行与直接执行，记录最大原模块槽数、内部共享和切点扇出。联测入口留在 bench-native-first.py。maintenance-first.py 的拒因校验在第一次联测前收窄到签名明确的两个错误码。完整脚本摘要见每次联测 JSON 的 files_sha256。采集器和报告生成器分别有 collect-first.py 和 report-first.py。

版本 1 编译器副本 wx3-at-bench1.txt 摘要为 9e4567362cea9c7c21b79b128c07678a4307c23961f6d6e60032b057f2984f06。在不同版本上复算旧报告时，先在独立工作副本把相同摘要版本用作 third/wx3.py，不动现版。摘要检查有意阻止新、旧结果混报。verify1.log 同时列出六个故意损坏的拦截。collector-input.json 在公开 shared 程序中间插入一次移除全部 let 的版本再返回原稿，每一步含一条有效输入和一条把布尔值换成整数的输入。被拒程序不得继续执行。仅采集器的示例 text 是人为两行文本，用来检查行编辑器和编译输入的独立性，不计入维护试验。示例与记录留在 B 线。

维护初改先用 second/maintenance.json 的 changed_lines 逐稿对照，原题组 8，灯组 10，均匹配。正式计时只读取标签与源码，单独产生声明、目标与合法性。首稿与实跑没有未解释异常。

## 联合接口候选版

候选版使用 wx3-at-bench2.txt 所存的 48436c352dc0a6cfb8a6e5cc4d238b6efb33ef825aa51fdeacd6cca89ce5b443。首版交卷保留为 submission-v1.md。新联合实验另测，主表没有混入联合声明。更新复验器核对编译器新增的输出共享字段、规范序列与计划封存字节，并复放联合试验。首版复验可在对应版本副本执行 verify.py 1，当前默认参数为 2。采集接口用临时子目录再测一次，三个运行文件以外无项目材料，标准输入由测试端另给，未写入分发接口。

```powershell
python -B -X utf8 R26-B/third/cost/bench.py > R26-B/third/cost/bench2.json 2> R26-B/third/cost/bench2.stderr
python -B -X utf8 R26-B/third/cost/maintenance.py > R26-B/third/cost/maintenance2.json 2> R26-B/third/cost/maintenance2.stderr
python -B -X utf8 R26-B/third/cost/report.py R26-B/third/cost/bench2.json R26-B/third/cost/maintenance2.json > R26-B/third/cost/tables2.md 2> R26-B/third/cost/tables2.stderr
Get-Content -Raw -Encoding utf8 R26-B/third/cost/collector-input.json | python -B -X utf8 R26-B/third/cost/collect.py > R26-B/third/cost/collector-result2.json 2> R26-B/third/cost/collector2.stderr
python -B -X utf8 R26-B/third/cost/joint.py > R26-B/third/cost/joint2.json 2> R26-B/third/cost/joint2.stderr
python -B -X utf8 R26-B/third/cost/verify.py 2 > R26-B/third/cost/verify2.log 2> R26-B/third/cost/verify2.stderr
python -B -X utf8 R26-B/third/cost/isolate.py > R26-B/third/cost/isolated2.log 2> R26-B/third/cost/isolated2.stderr
```

候选版以上七个命令均返回 0，标准错误均为空。编写本记录时的一次文档补丁引用了不匹配的行，未写入，按最后一行重新追加本段。
