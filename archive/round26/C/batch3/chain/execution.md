# 执行与纠错记录

目录为 C/R26-C/batch3/chain，以下时间取本机时区 +08:00。这是人工保留的关键命令和错误摘录，未声称自动抄录所有终端内容。

- 2026-12-28 20:23:20 先执行 `python -B -X utf8 oracle.py`，写出三、四输入全部预期与 SHA-256 清单，报告上级。其后读取 B 的公开交接单和其中指定的 R26-B.1.zip。接手时已读的三线公共文档本身含往期汇总。
- 检查 `batch3` 和 `frozen/lab` 时遇到尚未建目录的提示。创建本任务目录，待主会话准备完成后，核冻结包和依赖，未改冻结目录。一次使用 `Get-Content -LiteralPath .../*.py` 列旧样本无输出，改用 `-Path` 阅读公开示例。均非受测入口失败。
- 先试 `trial.test` 的或非双层与 N1，再运行 `python -B -X utf8 trial.py`。按三、四输入顺次尝试，逐项错误分别写入 `mismatches.json`，实收空数组。严格模式按请求拒绝属于预期行为，逐行保留于 `observed3.jsonl.gz`、`observed4.jsonl.gz`。
- 五输入补充判断器在 20:26:24 的独立试跑失败。原稿留存 `norm5-initial.txt`，没有用失败版本生成最终表。首条命令和异常关键信息如下。

~~~text
python -B -X utf8 -c "import norm5 as m;print(m.canonical(0x96696996)[1:]);print(m.canonical(0x96696996)[0]==(m.OLD.parents[1]/'../R25/translated/parity5.nand').resolve().read_bytes())"
File ".../norm5.py", line 102, in canonical
    lines.append('emit '+append(target))
File ".../norm5.py", line 98, in append
    x,y=append(a),append(b)
File ".../norm5.py", line 98, in append
    x,y=append(a),append(b)
File ".../norm5.py", line 97, in append
    assert (ALL-(a&b))==t and max(depth(a),depth(b))+1==depth(t)
AssertionError
~~~

检查原索引结构。前半是 32 位编号，后半是 32 个按位列，各列宽应为文件字节数的 1/64。初稿写成 1/256。20:26:32 只修正这一处，再试上条命令，收到 `(63, 7)` 与 `True`。独立修复前未运行该部分新旧对照，未改三、四输入预锁文件。

- 再执行 `python -B -X utf8 compat.py`、`python -B -X utf8 special.py`，完整兼容差异见 `compat.json` 的 failures，定向差异见 `cases.json` 的 discrepancies。全部为空。预期的四行选择器差异见 compat.json，50 对预期拒绝的错误类别和原话见 old.jsonl、new.jsonl 中 mode=bad。
- 复跑命令 `python -B -X utf8 rerun.py`，输出另存 `rerun.log`。同环境回放已有文件时直接进行内容比对，不能静默覆盖。未运行私题、未向外部发消息。
