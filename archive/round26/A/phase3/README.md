# 唯向 A 线第三批　交付索引

从 WX26 的 A 目录使用 Python 3.13 和 PowerShell 7，保留断言。所有相对文件名均从 R26-A/phase3 算起。原始数据及源程序留在本地。研究报告分为 REPORT.md（四层上限、旁路与代价）和 IDENTITY.md（属性、配准与唯一性）。result.json 沿用交付模板，agenda38.csv 保留全部原字段并逐项追加本批复核。

## 快速核验

~~~powershell
python -I -B -X utf8 R26-A/phase3/core/verify.py
python -B -X utf8 R26-A/phase3/core/checkfront.py
python -I -B -X utf8 R26-A/phase3/cli/audit_cli.py
python -I -B -X utf8 R26-A/phase3/cross/verify.py --source
python -B -X utf8 R26-A/phase3/rebuild.py --four
python -B -X utf8 R26-A/phase3/review_index.py
python -B -X utf8 ../desk.py A verify
python -B -X utf8 ../desk.py A status
~~~

重建不访问外部服务，在本研究目录下生成临时副本，结束时清理。--four 选项需要 PowerShell 7 的 Add-Type，重新计算两张四输入索引。不带该选项使用已核散列的索引。命令不会再次发起任何模型任务。不要重新执行 cli/launch.ps1。

## 数据入口

| 需要复查的内容 | 文件与含义 |
|---|---|
| 300 条各自可行性 | core/chains.csv。L1 至 L4 为用户四级条件，L5 和 L6 是分别允许普通常量和干预后稳定常量的扩展对照 |
| 单条与同图实图 | core/proofs.json。按 H 和 levels 的零基下标找到 witnesses。pairs 为 t,a,b 三元组，仅指定所需祖先锥，未涉及位置可任取原最浅父对补表 |
| 分组、冲突和差集 | core/targets114.csv、multi36.csv、conflicts.csv、subsets.csv。X 是无解，其他数字是上述 witnesses 的零基位置。单例排除也计入冲突文件。difference.csv 以两位分别表示旧选图、新选图是否命中，精确命中集合和“至少要求这些项”须分开 |
| 实表与上界 | core/table1.csv 至 table6.csv，均为 253 个非输入位置，投影 170、204、240 另给。core/domain.csv 为合法域，cuts.csv 为 888 个条件选择 |
| 最少改动的严格表 | core/min_v01_most.csv、min_ret_most.csv、dual_v01_most.csv、dual_ret_most.csv。min 为逐点最浅，dual 为固定三点深 4 且两个承诺都成立。v01 指 0.1，ret 指首批推荐表 |
| 前沿与计数 | core/front_*.csv 每行提供完整改动清单与重数。countverify 提供独立精确计数。cost 的两套前沿和 52 张表比较共享门、展开树、深度和改动 |
| 11 项旁路及修复 | core/bypass11.csv、repair_bound.csv、repair_all.csv、repair_only11.csv、patch_*.csv 与 bypass/report.md。core/compare_summary.csv 为主要基线各判据的命中、覆盖、多候选对照 |
| 放宽深度 | fixed/summary.md，core/adjusted_profiles.json、dual_bound.csv、depth_domain.csv、cut_domain_changes.csv、retest129.csv。仅目标、仅全表 H、内部可加深分别计 |
| Q05 与 Q10 | identity/freeze.md 与 P1-1-summary.md；core/nand_protocol.md、hidden.log、collision*.csv。core/query4.py 左编号 右编号 可查静态不足的全部反例；core/role_witness.py 左编号 右编号 给自适应树 |
| 四输入二进制格式 | core/Q10_four_reps.txt 列代表。两张 gzip 解包后按左代表行、右代表列，每格一字节。Q10_four.gz 从低到高标记交换 01、02、03、12、13、23 能否改变输出族。adaptive.gz 为 32×自适应最坏询问数加可出现的不同输出族数 |
| Q11、Q19 | core/Q11_initial.csv、Q11_added.csv、Q11_changes.csv、Q19.csv 和 rolelower/conclusion.md |
| 给 B 线的公开意见 | cross/A-公开复核意见.md、Q37-supplement.md。未读取或认证 B 的私有资料 |
| CLI 原件与验收 | cli/requests.json、CLI01 至 CLI05 的原始 txt 和诊断 json，overlap.json、acceptance.md、validation.log。CLI03 超时，零字节文件表示无交卷，不计成功 |
| 审阅和归档 | A017 起检查点及答复、review 中的原始提交和响应、receipts.json 索引。以本副本 desk 状态为准，黄灯不作数学反证或验收通过 |

## 原稿、重建及独立性

盲算和独立复核人员不接收旧程序、旧结论或其他人的答案。主会话知道用户给出的摘要。log/before_external.json 固定独立程序和结果后，才对照指定的协调程序。core/compare.py 只装入该程序的 compose 和 score 两个公开函数，不执行其跨线数据读取。核心表核验不依赖协调程序。log/*.zip 为本地原件包，配套同名 json 按相对路径逐文件记录散列。各原案的验证输出、试算、错误和后续复演分开，不把复演日志冒充原始控制台记录。

第三批共 9 个单层内置子任务。blind 严格独立求解，upper 完整响应独立求解，bypass 常量与信息依赖，cost 双承诺开销，fixed 三点深度域严格界，countverify 前沿独立计数，identity 匿名属性，cross 公开跨域复核，rolelower 标签下界。另有 5 个官方 CLI 进程处理不同公开数学任务，不能把两者混计。

登记遇到的技术问题包括首个模型括号、计数变量名、放宽域误用 CSV 读取器，失败稿及修复均保留。A025 首次登记缺直接控制台日志，重新捕获并核对掩码散列后才成功。A031 生成提示时比较器对换行的处理不同，重新读取原文件逐句核对后仅发送一次。Q37 首份导出有整数类型差异，原始失败和修正见 cross。A001 至 A016 使用原目录结构，本批只追加，核对脚本兼容 A011 的原始完整行提取。
