# 唯向第 26 轮 B 线 · 公开复验包 1

适用于相同三线交接基线。请在独立副本中复验。将包内文件置于该副本的空白研究目录内，目录上一级应已有原包的 history 和 shared。保留原版本。以下命令从研究目录执行，Python 3.10 以上，勿用 -O。未附任何评测题、其它线内容或外审原文。

```powershell
python -B -X utf8 accept.py
python -B -X utf8 accept.py --full
python -B -X utf8 wx26.py samples/N3.py --declare samples/N3.json
python -B -X utf8 wx26.py samples/N3.py --declare samples/N3.strict.json
python -B -X utf8 wx26.py samples/N3.py --declare samples/N3.staged.json --replay samples/N3.plan.json
```

快速检查核对冻结清单、公开样例、计划破坏、缓存、登记与菜单修复。全量检查另验二输入菜单路径、两批链的明细字节及四语言归档行为对照，在新建 recheck-* 及 compat 目录保留证据。全量检查会在本研究目录内复制历史 R25。重新运行历史原生环境可另用 `python -B -X utf8 compat/check.py base`，需本机 Node、Python SQLite、C# 编译器与运行环境。本地的受控原生复跑仅使用已校验的固定样本。它不接受外部任意代码。

## 接口

无声明时输出 0.1 规范 UTF-8 字节。声明为独立 JSON，source 限当前文件名，order 逐项对应形参，换序需另给 --order。required 项含 name、布尔 meaning 和 use=ancestor。支持 Python、JavaScript、C# 简单局部单赋值。声明表达式用受限 Python 布尔写法，也接受大写 AND、OR、NOT、XOR。SQL 原子集不提供局部绑定，提出声明会拒绝。报告、严格、分段策略依次为 report、strict、staged。语法、角色、数据或不支持项返回 1，旧入口不等价返回 2，严格模式缺口返回 3 并省略规范源码。分段仅一处有影响的切点，一个额外输入，外段必须依赖两者。回放必须同时给独立保存的原文和声明，不能只相信计划自带的摘要。

首参数占行号最低位。图上要求原值为真祖先，输出自身不算。切断局部绑定并分别强制假、真可检测无影响的绑定。路径从输出回溯到前置点。N1–N4 严格退出码为 0、3、3、0，分段各交接一位，实际门数为 2、10、5、3。N3、N4 输出同为 248，缓存与回放必须区分。三输入链把每个参数都有效的二元 F、G 各十种配对，外端依次占三个位置。四输入将内层改为三元，外端有四个位置。枚举程序独立构造合取或析取表达式，逐行比中间位和输出，最后对照历史。判据只涉及原表与分段，不判定其它最浅图。

Q04 使用受信宿主和两个独立批准的有限契约。注册入口见 q04/scope.py。仅库存回滚，按角色交集先鉴权，再验预算，一次收全费，执行失败不退款。容量 4 的额外试题使用宿主整数。Q29 用 `q29.py` 内的 menu、step、finish、repair。预算按联合不同门数，输入位串顺序为 xy，未知掩码按 00、01、10、11。可选 required 的 output 和 point 指定哪一输出必须用哪个派生点。候选数超过 65536 返回未决。两组扩充统计在完整规格上重叠，不能相加。

验收方可从原始二进制父表自行构图和计算，保留逐例不一致与首个失败。公开测试只供回归，不代表独立评测已经完成。
