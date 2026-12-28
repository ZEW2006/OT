# 三输入声明检查器

从软件包根运行，Python 3.10 及以上标准库。程序只往标准输出写 JSON，输入为相邻目录 public 的公开表。换表可把 --table 改为同格式 CSV 或 BIN 路径。默认 recommended。检查结果失败或未决仍返回退出码 0，无效输入返回 2。

~~~powershell
python -B -X utf8 graph/check.py one --table recommended --outer z --cut 119 --target 248 --g 13
python -B -X utf8 graph/check.py one --table canon --outer z --f 7 --target 248
python -B -X utf8 graph/check.py scan --table recommended
python -B -X utf8 graph/check.py scan --table canon --details
~~~

- 输入行号为 x + 2y + 4z，掩码第 i 位表示第 i 行的值。xyz 字符串按 x、y、z 顺序显示。
- --outer 给出新输入。--cut 是三输入图上的节点号。也可以用 --f 代替，按去掉新输入后的原序把二元 F 提升到三输入。--target 是输出号。--g 指定外层 G(u,新输入)，掩码行号 u + 2×新输入。二元编号范围 0–15，三元编号范围 0–255。
- --cut 接受任意三元节点，不能据此认定该节点来自原程序某个局部定义。--f 只接受二元功能。scan 固定为每个形参都有效的全部二元 F、G，枚举三个新输入位置。--details 添加逐条报告。
- 结果 facts 分开记录真祖先、影响、与 G 全部一致、无旧输入旁路。levels 逐级累计前面的条件。缺少独立 G 时 L3、L4 均为 null，另附 unresolved，仍单独给出物理旁路。g_coherent 检查未干预时的组合声明。
- positive_path、negative_path 从输出向上游追溯，二者可共存。cut_pins_in_cone 为 [消费点, 从 0 起的父端口序号] 列表。统一替换每个用处，自配的两个脚也都替换。切点等于输出时本输出锥内没有用处，不替换输出读口本身。
- forced_masks 与 expected_masks 依次给出强制 0、1 的八行真值。influence_rows 给出所有影响行，g_mismatches 给出全部逐行反例。old_semantic 记录强制后仍有效的旧输入。terminal_nodes 与两类 bypass 路径在碰到切点或新输入时立即停止。物理路径按顶点序列去重，自配只算一条路径。
- 表须完整且逐点最浅。CSV 列为 t,depth,a,b,changed，只含派生点，标志为 0 或 1。单表检查按实际父对判断，不以 changed 作为证明。BIN 按编号连续存放小端 <BHHH，依次为深度、展开数、两父点，展开数不参与干预。投影为 170、204、240。
