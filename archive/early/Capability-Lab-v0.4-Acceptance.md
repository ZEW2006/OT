# 唯一定向性语言 v0.4　独立验收

**结论：研究交付通过，三元构造及规范前端达标，4 位摘要联合指标已被证明不可能。** 这些结论适用于本轮指定的有限模型。Windows 原生一键复验有兼容性问题，附录给出可独立使用的复核脚本。

审查日期为 2026-12-26。受验文件为 Capability-Lab-v0.4.zip，SHA-256 为 `73d0f6cbb6ec76c663cf44deca07c1074e93ea821d180c768cffbc7a7d6ec346`。原包未修改。包内任务书、v0.3 基线均与原交付逐字节一致。

## 1　选择哪张表

| 每点搭档上限 | 能否覆盖全部 256 个函数 | 全表最小深度 | 本次证据 |
|---:|---|---|---|
| 1 | 不能 | 无解 | 253 个门至少需要 378 个名额，只有 256 个 |
| 2 | 能 | 14～29 层 | 13 层不足，29 层有完整表 |
| 3 | 能 | 7～9 层 | 6 层不足，9 层有完整表 |
| 4 | 能 | 恰好 6 层 | 5 层上界 245，6 层有完整表 |

**若只选一张表供后续设计使用，选 k4d6。** 三个投影、253 条有序生成规则，无免费常量，自配对占一个搭档。全部 65,536 个有序对中接受 253 个，拒绝 65,283 个。最深 6 层，最长树式表达式 286 字符，规范 DAG 最长 247 字符。规范 DAG 通过局部引用复用计算结果，禁止用户直接写入任意位置编号。

若优先追求搭档最少，三元中两个搭档依旧够用。现有两搭档见证全表深 29 层，最长树式文本 22,435,456 字符，4,096 字符上限只容纳 69 个位置。规范 DAG 允许 256 个位置全部输入。这些长度属于这张见证表，不能说所有两搭档方案都有相同代价。

**生成定义唯一，依赖路径仍可有多条。** k4d6 的最大单源路径数是 15。主约束内最小可达路径上限仍在 4～6 之间。若将 12 层设为硬约束，最少需要 3 个搭档。

## 2　4 位为什么不够

单步任务 A 只问能否连接。起点被压缩，方向和另一个操作数完全可见。253 条规则产生 506 个带方向的合法请求，自配对的两个方向都计入。

在零误放要求下，同一个码字代表的所有起点都必须能通过同一动作。对方最多有 4 个搭档，故每个有贡献的分组最多 4 个成员。多人组至多共用 4 个动作，单人组至多 5 个。一个组最多贡献 16 个正确放行。至少有一个不能再接任何门的位置，它所在的组贡献为零。于是 4 位的 16 组至多放行 15×16=240 个合法请求，至少误拒 266/506，约 52.57%。目标要求放行至少 355 个，已经无法达到。

在 k4d6 这张具体表上，优化单步 A 的 4 位编码至多放行 78/506，误拒至少 84.58%。这是为单项单独优化的上限。固定的 4 位共用优化方案实际放行 65/506。不能把两组成绩互换。三张主测表的 6 位单步 A 上限分别为 303、302、311，均不能达标；每张表都有 7 位共用方案通过联合门槛。其他所有可能表能否用 5 或 6 位过线，未定。

## 3　7 位到底省了什么

对 k4d6 逐点复算得到 124 个有后续搭档的位置和 132 个没有搭档的位置。7 位 context 分组给前 124 个位置各一个码字，后 132 个共用码字 0。对任何至少执行一步的请求，这 132 个位置在第一步就会被拒绝。因此 125 类足以精确回答后续合法性及末端单调、仿射检查。还需公共表、拒绝标志和末步信息。

位置 0 与位置 1 是最短的提醒。二者的后续摘要都为 0，但输入 000 时，一个输出 0，另一个输出 1。若要知道正在执行哪个函数，256 个位置仍需 8 位定长身份。若允许日后给终点新增搭档，还要重验旧摘要能否继续安全使用。

**设计判断。** 建议保留完整能力身份，连接资格按规则版本单独计算。下一轮优先考察增量扩展。新增一条合法能力规则，测量旧定义、已编译程序和摘要分别需要重写多少。这能直接检验原始目标中“新能力加入后，已有位置仍然固定”的部分。

## 4　证据与复验条件

- 独立脚本不导入交付包的求解器、判定器或验表器。复算 382 项清单、15 张表的逐行布尔语义、深度、搭档数、树式长度及覆盖。三张主测表另行计算后续等价类，结果为 159、150、125。
- 独立交叉检查三张表的一步与两步整链判定。覆盖单侧和双侧摘要、3 种方案、0～8 位、5 类任务，共 1,620 行。TP、FN 及零误放条件均相符。空起点组合通过观察原像大小计入，不声称逐条执行全部负例。逐步和位图模式另由包内重算及运行时测试覆盖。
- 独立重验两份整数覆盖证书。四搭档五层共 23,671 项，分子 245,208,979。两搭档十二层共 209,262 项，分子 215,910,214。分母均为一百万。两搭档十三层的额外前缀证明、固定表 126 项单目标最优值采用包内独立证书检查器验证。
- Windows、Python 3.13.17。原入口按 Linux/WSL 编写。复验时在包外适配 Linux 的 resource 统计，未测 Linux 峰值内存。完整模式发出的 37 个命令中 32 个首次通过。其余 5 个涉及命令行换行符、中文路径下的子进程编码。分别将成功输出的 CRLF 规范为 LF、给相关子进程显式指定 UTF-8 后，普通和优化模式的前端与状态检查、原版基线复核均通过。未改变判定条件或基准结果。原版 Windows 一键运行仍需适配。
- 未重新运行随机搜索、数值求解器和浏览器截图测试。最优性依据可行见证及排除更小界限的证明。没有找到改变主结论的错误。三元结果不能外推到任意元数或通用语言，尤其无法证明全部程序都能获得唯一实现。

## 附录　独立复核代码

将下列两个代码块按标题分别保存到同一独立目录，切换到 v0.4 解压后包含 README.md 的目录，用 Python 3.13 依次运行两段脚本。仅依赖标准库，不写入受验目录。脚本覆盖上面列出的独立交叉检查，完整回归和变异测试使用交付包自己的 verify 目录。

### external_check.py

```python
"""Read-only cross-check for the v0.4 package, Python standard library. Run from its root."""
from pathlib import Path
from itertools import combinations, product
from collections import Counter, defaultdict
import hashlib,csv,json

def check(condition,why):
    if not condition: raise ValueError(why)
def readcsv(path):
    with open(path,encoding='utf-8-sig') as f: return list(csv.DictReader(f))
def load(path): return json.loads(Path(path).read_bytes())
def vector(k): return tuple(map(int,format(k,'08b')[::-1]))
def index(t): return sum(v*2**j for j,v in enumerate(t))
def N(a,b):return tuple(1-int(x and y) for x,y in zip(a,b))
def properties(c):
    t=vector(c)
    mono=all(t[i]<=t[j] for i in range(8) for j in range(8) if i&j==i)
    affine=all(t[0]^t[i]^t[j]^t[i^j]==0 for i,j in product(range(8),repeat=2))
    return (True,mono,affine)
def verify():
    lines=Path('SHA256SUMS.txt').read_text(encoding='utf8').splitlines()
    for line in lines:
        digest,name=line.split('  ',1)
        check(hashlib.sha256(Path(name).read_bytes()).hexdigest()==digest,name)
    print('manifest',len(lines))
    keys={r['table']:r for r in readcsv('data/table_audit/index.csv')}
    for file in sorted(Path('data/tables').glob('*.json')):
        raw=load(file); name=raw['id']; record=keys[name]
        vs={index(column):tuple(column) for column in zip(*product((0,1),repeat=3))}
        if 'T' in raw['inputs']:vs[255]=(1,)*8
        check(set(vs)==set(raw['inputs'].values()),'inputs')
        pairs=defaultdict(set)
        depth=dict.fromkeys(vs,0); size=dict.fromkeys(vs,1)
        transitions=[{} for _ in range(256)]
        for step in raw['rules']:
            a,b,c=[step[i] for i in 'abc']
            check(a<=b and a in vs and b in vs and c not in vs, (name,step))
            vs[c]=N(vs[a],vs[b]);check(c==index(vs[c]),('value',step))
            depth[c]=1+max(depth[a],depth[b]);size[c]=4+size[a]+size[b]
            check(step['d']==depth[c],('d',step))
            pairs[a].add(b);pairs[b].add(a)
            transitions[a][b]=c;transitions[b][256+a]=c
        check(set(vs)==set(range(256)),name)
        stats=(max(map(len,pairs.values())),max(depth.values()),max(size.values()),sum(v<=4096 for v in size.values()))
        check(stats==tuple(int(record[k]) for k in ('k_partners','D','max_tree_bytes','tree')),name)
        print(name,'k D max_tree usable_trees',*stats,'no outgoing',256-len(pairs))
        if name not in ('first','loc_k4d7','k4d6'):continue
        # A nonempty continuation is a word in a partial deterministic automaton.
        colors=[0]*256
        while True:
            sigs=[tuple(sorted((act,properties(c),colors[c]) for act,c in t.items())) for t in transitions]
            ids={};new=[ids.setdefault(v,len(ids)) for v in sigs]
            if new==colors:break
            colors=new
        print('nonempty tests',len(ids),'largest class',max(Counter(colors).values()))
        summary=Path('data/summary')/name
        check(len(ids)==load('data/summary/exact.json')[name]['combined']['classes'],'classes')
        part=load(summary/'partitions.json')
        scores=readcsv(summary/'scores.csv')
        requests=[(a,(m,),b) for a,t in enumerate(transitions) for m,b in t.items()]
        for h in (1,2):
            # For A/C count positives per observation, and infer the full number of hidden inputs.
            for method,params in part.items():
                for width,block in params.items():
                    sizes=Counter(block)
                    for both in [False,True]:
                        modes='both' if both else 'one'
                        hits=defaultdict(Counter)
                        for f,path,z in requests:
                            if both: path=tuple((m//256,block[m%256]) for m in path)
                            hits[(block[f],path)][properties(z)]+=1
                        counts=[0]*5
                        for (x,word),ends in hits.items():
                            mult=sizes[x]
                            if both:
                                for _,m in word:mult*=sizes[m]
                            total=sum(ends.values())
                            for i in range(3):
                                if all(kind[i] for kind in ends):
                                    if mult==total:counts[i]+=total
                                    if i:counts[i+2]+=total
                        found={row['task']:row for row in scores if row['method']==method and row['mode']=='direct'
                               and row['b']==width and row['h']==str(h) and row['scope']==modes}
                        for j,task in enumerate(('A','C_mono','C_affine','B_mono','B_affine')):
                            rec=found[task]; positive=sum(properties(z)[j if j<=2 else j-2] for f,p,z in requests)
                            check(int(rec['TP'])==counts[j] and int(rec['FP'])==0 and int(rec['FN'])==positive-counts[j],
                                  (name,h,method,width,modes,task))
            print('depth',h,'positive',len(requests),'all direct modes matched')
            requests=[(f,p+(m,),z) for f,p,b in requests for m,z in transitions[b].items()]
    print('all independent checks passed')
if __name__=='__main__':verify()
```

### more_checks.py

```python
from external_check import *
from itertools import permutations
rows=list(product(range(2),repeat=3))
root={index(t) for t in zip(*rows)}
earliest={v:0 for v in root}
while len(earliest)<256:
    reached={index(N(vector(a),vector(b))) for a,b in product(earliest,repeat=2)}
    delta=reached-earliest.keys()
    check(delta,'no progress')
    earliest.update(dict.fromkeys(delta,max(earliest.values())+1))
print('earliest',sorted(Counter(earliest.values()).items()))
orbits={}
for v in range(256):
    orbits[v]=min(index([vector(v)[rows.index(tuple(r[i] for i in perm))] for r in rows]) for perm in permutations(range(3)))
for k,D in [(4,5),(2,12)]:
    cert=load(f'data/bounds/dual{k}d{D}.json')
    scale=cert['scale']
    check(scale>0 and type(scale) is int,'scale')
    weights={tuple(t[:-1]):t[-1] for t in cert['multipliers']}
    check(len(weights)==len(cert['multipliers']) and all(type(w) is int and w>=0 for w in weights.values()),'weights')
    def price(label,node,t=0):
        if label=='cover':return weights.get((label,orbits[node]),0)
        return sum(weights.get((label,orbits[node],i),0) for i in range(t,D+1))
    cap={(i,t):price('cap',i,t) for i,t in product(range(256),range(1,D+2))}
    inv={(i,t):price('inv',i,t) for i,t in cap}
    budget=3*scale+sum(price('cover',v) for v in set(range(256))-root)+sum(k*cap[v,1]+inv[v,1] for v in root)
    tested=0
    for t in range(1,D+1):
        pool=sorted(v for v in earliest if earliest[v]<t)
        for a,b in list(combinations(pool,2))+[(v,v) for v in pool]:
            c=255-(a&b)
            if c in root or c in (a,b) or a!=b and a&b in (a,b):continue
            cost=price('cover',c)+sum(cap[v,t] for v in {a,b})+(inv[a,t] if a==b else 0)
            rebate=k*cap[c,t+1]+(inv[c,t+1] if a!=b else 0)
            check(cost>=rebate+scale,(a,b,c,t))
            tested+=1
    print('certificate',k,D,tested,budget,scale,budget//scale)
    check(budget//scale<256,'insufficient')
tab=load('data/tables/k4d6.json')
live={r[v] for r in tab['rules'] for v in ('a','b')}
mapping=load('data/summary/k4d6/partitions.json')['context']['7']
check(len(live)==124 and len({mapping[v] for v in live})==124,'active')
check({mapping[v] for v in set(range(256))-live}=={0} and 0 not in {mapping[v] for v in live},'terminal')
check(0 not in live and 1 not in live and vector(0)[0]!=vector(1)[0],'terminal witness')
print('124 active singles and 132 terminals. Example 0 and 1, at 000',vector(0)[0],vector(1)[0])
```
