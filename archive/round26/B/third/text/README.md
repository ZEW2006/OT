# WX3 文本程序入口

在上级目录运行 Python 3.10 或更高版本，保留断言。入口依赖同目录 wx3.py 和 front/translate.py，只用标准库。库接口 `wxc.parse(text)` 读 WX3 文本，`wxc.read(path,meta=None)` 按后缀读文本、JSON 中间表示或外部程序。外部元数据可传路径或字典。任何输入都不作为主机代码执行。

```text
wx3(a:bool,b:bool,c:bool)
let denied = nand(a,b)
let both = not(denied)
out answer = or(both,c)
keep denied as denied -> answer barrier old(a,b) is nand(a,b) expect or(not($),c)
keep both as both -> answer barrier old(a,b) is and(a,b) expect or($,c)
joint(denied,both) -> answer expect or($both,c)
```

ASCII 一行一句，可加空行和 # 行尾注释。头部给出有序输入，类型为 bool、u2、u3、u4。let 写在第一个 out 前，out 的先后决定输出端口顺序。名字最长 48 个字符，字母或下划线开头，之后也可用数字。true、false、unknown 保留。表达式可以是变量、布尔常量、lit(u3,0)、bit(total,2)、not(x)、mux(条件,真值,假值) 或二元运算 nand、and、or、xor、eq、lt、wide、add。wide 加宽一位，add 按操作数宽度取模。输入总宽至多 8 位。

keep 在 as 前给出源局部名，后面给出保留点别名。箭头之后依次为目标输出、级别 path、effect、response 或 barrier 四选一、可选 old 列表、is 及原输入上的含义、可选 expect 及响应。省略 old 时编译器按含义中的输入引用确定。单个期望中 $ 代表干预值。joint 必须列出对同一输出已声明的多个别名，分别用 $别名 指定干预值。省略 expect 或写 expect unknown 表示缺少响应规格。response、barrier 和 joint 此时返回未决。文本解析只校验语法和基本结构，使用 check 获得编译器的类型、含义、路径与响应判定。

```powershell
python -B -X utf8 wxc.py ir public/orders.wx3
python -B -X utf8 wxc.py check public/shared.wx3
python -B -X utf8 wxc.py compile public/shared.wx3 | Set-Content -Encoding utf8 plan.json
python -B -X utf8 wxc.py run public/orders.wx3 --data '{"left":2,"right":3,"ship":true}'
python -B -X utf8 wxc.py trace public/nor.wx3 --data '{"a":false,"b":true,"c":false}'
python -B -X utf8 wxc.py probe public/shared.wx3 --data '{"a":false,"b":false,"c":false}' --force '{"denied":true,"both":true}'
python -B -X utf8 wxc.py truth front/public/stock/program.js --meta front/public/stock/meta.json
python -B -X utf8 wxc.py replay public/shared.wx3 --plan plan.json
```

ir 输出中间表示，另存成 .json 后也可作为输入。check 给出诊断。compile 输出规范计划。run 仅返回输出，trace 附保留点，probe 对指定别名实施有类型的干预。truth 穷举输入，replay 用源重建并严格校验计划再全枚举。四种外部后缀 .py、.js、.cs、.sql 须配 --meta。不要给其他输入配元数据。程序或中间表示上限 128 KiB，外部源码 8 KiB，元数据 64 KiB，计划 16 MiB。成功返回 0，输入无效返回 1，响应未决返回 2，承诺不成立返回 3。命令行本身用法错误可能由 argparse 返回 2。
