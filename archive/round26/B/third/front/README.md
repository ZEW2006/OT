# WX3 的四个受限前端

以本目录为工作目录。只用 Python 3.10 以上标准库。命令输出 WX3 JSON，拒绝时退出码为 2。

```powershell
python -B -X utf8 translate.py py public/n3/program.py public/n3/meta.json
python -B -X utf8 translate.py js public/n4/program.js public/n4/meta.json
python -B -X utf8 translate.py cs public/stock/program.cs public/stock/meta.json
python -B -X utf8 translate.py sql public/stock/program.sql public/stock/meta.json
```

库接口 `translate(lang, text, meta)` 接受语言标记、源码字符串和已解码的元数据对象，返回普通字典。拒绝时抛出 `ValueError`。转译过程不执行源码。调用方若自行读元数据，应拒绝重复的 JSON 字段。命令行已做这一检查。

## 文件与语法

每组的 `meta.json` 含输入名及类型的有序二元组数组 `inputs`、输出名有序数组 `outputs` 和承诺数组 `keep`。无承诺用空数组。各语言的形参及输出顺序必须与声明一致。C# 还核对 bool 或 int 形参。整数宽度来自声明，各宿主只在该有限输入域内比较。

- Python 仅接收 `def run(...)`，局部量依次赋值，末句返回键为字面串的字典。用 AST 提取表达式，可写 `x if cond else y`。
- JavaScript 使用 `function run(...)`，局部量用 `const`，返回带显式属性名的对象。只接受严格相等或严格不等。禁止在 return 后换行。
- C# 使用 `public static class Program` 中的静态方法 `public static object Run(...)`，局部量用 `var`，返回具名属性的匿名对象。C# 和 JavaScript 的分支为 `(cond ? x : y)`。
- SQLite SQL 使用 `WITH`，首个 CTE 按顺序将 `:a AS a` 等命名参数组成一行。之后每个 CTE 必须从前一个读出 `*`，并添加一个显式别名列。末句 SELECT 列出具名输出。分支用 `(CASE WHEN cond THEN x ELSE y END)`。SQL 关键字按示例大写，布尔输入只取 0、1。

后三种语法对每个运算都要求括号。标识符为小写 ASCII 字母开头，后跟小写字母、数字或下划线，最长 40 字符，避开保留字表。禁止局部重赋值或遮蔽形参。源码只收 ASCII，最多 8 KiB，命令行 JSON 上限 64 KiB。最多 64 个局部、32 个输出、32 项承诺，输入总宽最多 8 位。表达式有深度限制。

## 类型与运算

输入类型为 `bool`、`u2`、`u3`、`u4`。整数与布尔值严格区分。可用布尔与、或、非、同型相等或不等、无符号小于、布尔条件下的同型二选一。整数字面量须在同型操作数或另一分支的宽度范围内。两个没有宽度依据的整数常量不能自行决定宽度。

同宽整数相加默认加宽一位。超出 u4 拒绝。仅有 `((x + y) & mask)` 且掩码恰为该宽度全 1 时采用同宽模加法。单个位读取须形如 `(((x >> i) & 1) == 1)`，等号依各语言写法调整，位号从 0 起。任意位运算、隐式截断、调用、循环、副作用与 SQL 任意查询均不支持。

## 校验边界

`keep` 每项声明源局部名 `name`、角色 `as`、目标 `output`、级别 `level`、原输入 `old`、用原形参写的 `meaning`，以及由占位符 `$` 与外部形参构成的 `outer`。同一局部可向不同输出分别作承诺。前端先从源码提取绑定，再枚举合法输入核验 `meaning`，并检查 `outer` 使用的变量与类型。编译阶段另行检验路径、影响、完整响应和屏障。前端接受不代表这些性质已经成立。

独立分发只需 `translate.py`、本说明与 `public/`。样例是可阅读的输入，无须加载历史代码或任何实验记录。
