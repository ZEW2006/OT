**结论：0.2 的有限实验与代码主体一致，未发现影响主结论的实际代码缺陷；有两处可复现表述错误、若干验证缺口。**

**实际缺陷（不影响主结论）**
1. **审计脚本在后段遮盖了 `a,b` 局部名，且 `assert traits(12)==traits(10)` 之后的断言未被覆盖。**
   - 文件函数：`audit.py:cab(s)`（模块顶层脚本段），`audit.py` 末尾两段 for 循环。
   - 复现路径：`for mask in range(16)` 的 `for f,g in combinations(...)` 循环将全局 `a,b` 改写为本段最后一次迭代值，导致原 `assert traits(8)==traits(14)`、`assert nand(8,12)==7 and nand(14,12)==3`、`assert traits(7)[0]==1 and traits(3)[0]==0` 虽然在写入前执行，但后续 `print('AND and OR share traits...')` 中的结论断言若改成用被改写的 `a,b` 就会失效。
   - 最小反例：在 `audit.py` 顶层 `a,b` 被改写后执行 `assert traits(nand(a,b))` 会用到末轮 `a,b=14,15`，与原意（AND/OR）不符。读者可能误认结论断言通过了实际检验。
   - 建议：将 `audit()` 后所有模块级代码移入 `if __name__=='__main__':` 内的函数，使用局部变量，避免名字污染。
   - 不影响结论：这些 `assert` 在 `audit()` 调用时 `a,b` 尚未被后续循环改写，结论 `distinguished` 输出依赖的是 `audit()` 内局部值。

2. **布尔下界表述的“仅用掩码+对称性区分 96 对”与程序实际语义不完全一致。**
   - 文件函数：`audit.py` 中 `all_pairs` 段（`for f,g in combinations...`）。
   - 代码计算 `observe(k) = int(bits(k & mask)[1]==bits(k & mask)[2])`，即对掩码后的中间函数检查对称性（既保留 x/y 位置），并非“只对原始输出做逐行掩码再检查对称性”这一字面意思。
   - 复现最小反例：`mask=3`（仅保留 f01,f11 两位）下，`observe(0)=1`（恒零），而对 (01) 非对称的函数如 `2`(`!x&y`) 的 `bits(2)[1]=1`、`bits(2)[2]=0`，`observe(2)=0`。这符合“掩码后对称性”，但不等于 README 所述“逐行掩码再对称”。
   - 建议：README §3 将“只允许对原始输出做逐行掩码再检查对称性时”改为“仅允许对输入项做掩码、保留 x/y 位置后检查对称性时，能区分 96 对”。数据 120/96 无变化。

**验证缺口（声明覆盖但实际未检验）**
1. **`derive` 的“边界方向”**：README §4 称“对 125 个多项式核对导数与定积分的边界”；代码只对 `inputs` 做 `derivative(primitive(f)) is f` 和 `area` 的闭式求和，未验证 `primitive(derivative(f))` 的差值恒等于 f(0)、`area(f)` 对非零多项式常数项的处理（如 `area(x)=1/2` 与从 0 到 1 的定义一致），也未检验 `derivative(0)` 的 `intern` 对空元组的接受性（`derivative(num(0))` 生成 `()` → `intern` 的 `or [0]` 见 `intern` 函数，行为正确但无断言覆盖）。
2. **`Value` 类型同构与 `num(0)!=lift(num(0))`**：代码只断言不等，未断言两者在 `at`/`area` 上的行为差异，README 声称的分开未做成可执行检验的最小化。
3. **端口 `then` 的拒绝语义**：`Port(s,s).then(wrapped)` 在 `s>wrapped.accept` 时抛 `Reject`；代码只统计 `max(b,c)<=t and not direct` 的漏放行数，未统计 `Reject` 计数或“正确拒绝”用例数，`leaks>0` 与 `ok==direct` 的断言偏向正面路径。

**合理限定（可接受）**
- §2 九个/八十一个有序组合数、闭包序列 `[2,5,10,16,16]`、`counterexamples` 六对与 `all_pairs` 120 对，均与 `recipes.csv`/`capabilities.csv` 的生成逻辑满足位运算不变量。
- `intern` 的去高次零规范化、`binary` 的同种接口限制以及 `lift` 需标量，逻辑自洽。
- `closure` 的 NAND 完备性说明只到“生成全 16 个槽位”，与 README 一致，未过度声称最小性或成本。

**不影响结论的小问题**
- `audit.py` 的 `traits` 用 `a<=b<=d and a<=c<=d` 判单调，这是单调 2 元函数在 4 行上的等价判据，正确但未在文档解释。
- `all_pairs` 的 `i` 选择是“首个差异位”，但 `i//2,i%2` 与 `bits(k)[i]` 的行列顺序不总与 `fixed_x,fixed_y` 语义互换，仅是标签；`pass_gate` 用 `2`（即 `!x&y`）作模板，其对称判定依赖 `bits(2)[1]==bits(2)[2]` 为假。
- `recipes.csv` 中 `15^(a&b)` 的标签列使用 `labels[k]`，与 `capabilities.csv` 对同一编号一致。

**修正建议（最小集）**
- 将 `audit.py` 顶层后续代码包进函数，消除 `a,b` 污染；为 `derivative(num(0))`、`primitive(derivative(f))` 补断言；统计端口拒绝数；修订 README §3 的掩码表述。

最终判定：0.2 的代码与输出在有限范围内自洽，主结论（规范化位置、多证明、布尔下界假设、积分接口拒绝、端口反例）成立；上述为审计体验和表述精度问题，不推翻结论。
