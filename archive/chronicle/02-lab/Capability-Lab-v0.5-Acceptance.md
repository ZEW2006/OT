# 唯一定向性语言 v0.5　独立验收

2026 年 12 月 26 日　｜　主线实验　｜　原包未改动

**研究交付通过。** 原来的二元规则全部冻结时，搭档上限为 4 或 3 的指定旧表都能在 12 层内扩展到全部 256 个三元布尔函数。上限为 2 时，在同样的深度内连重写旧表也救不回来。Windows 一键复验仍有两处兼容问题，详见第六节。

**影响下一轮设计的发现**　同一套新增规则，用相同的四个旧点、每点只用一次，接到六张不同的旧表上，全部能造齐，但仅三张能在 12 层内造齐。要预留什么，至少包括哪个旧点、多少次搭配，以及它最晚能在第几层提供结果。

## 1　哪些旧表能直接长大

搭档上限 k 限制一个点能与多少个不同的点共同作为门的输入。自配只计一次。出口数计算实际参与新增门的不同旧点，跨接数计算新旧点共同参与的门数。以下主结果都从指定的 14 条规则出发。

| 原 k | 冻结历史的完整表深度 | 保持 k 且最多 12 层 | 证据 |
|---|---|---|---|
| 4 | 最优为 6 | 能完成 | 五层最多 248 个位置，六层已有 256 个位置 |
| 3 | 8 或 9 | 能完成 | 七层最多 238 个位置，九层有完整表，八层未知 |
| 2 | 最小值在 16 到 39 之间 | 无解 | 十二层最多 136 个，十五层最多 251 个，三十九层有完整表 |

旧 k=2 若另外授权提高到 3，已有保留原规则、深度 10 的完整表。若维持 k=2，解除历史冻结后，原证书仍把 12 层覆盖数限制在 215 以内。表内上界均为排除证据，未主张上界本身能达到。

我从任务包里的旧规则重新计算每一行真值。19 张主表均保留原 14 条定义和 16 个旧树表达式，加入 z 之后各新增 239 条规则。每表旧点之间的 256 种有序搭配仍是 14 种允许、242 种拒绝。检查全表 65,536 个有序请求，253 种进入该版本的定义。独立复算了最大路径数、深度、额度、展开长度和旧表达式原文。规范 DAG 的前端行为由包内验证器复测。k=2 的 39 层构造只有 55 个展开表达式符合树入口限制，使用 DAG 入口才覆盖全部 256 个位置。

**预留的两个下界不能相加使用。** 对原 k=4，若只开两个出口，它们必须各留至少两次搭配。120 对旧点中仅 12 对能区分全部四行旧输入，兼顾两次余额后只剩 (5,6) 和 (5,9)。两套均有十层见证。若总共只给三次跨接，可用 3、5、6 三个出口，各一次，深度 11。原 k=3 在十二层内至少需要三个出口、四次跨接，有同一张表达到。

两个出口 f、g 若能区分四行，固定 g 和 z 后仍有两行需要 f 来区分。假如 f 只有一次接入机会，与它搭配的新点只由 g、z 决定。只要这个新点在某组取零，NAND 就会把那两行都变成 1，往后再也无法分开。要避开这种情况，新点必须恒为 1，但恒真已经有旧位置，不能作为新点重建。对 g 同理。

## 2　新增独立对照　同一套规则能否跨历史复用

原 D3 的六次成功允许针对六张旧表分别安排新增规则。这里把条件再固定一层，直接取 `data/equal4/R00_one_proposal.json` 的最后 239 行，按原顺序分别接在六张留出历史之后。出口锁定为旧逻辑编号 3、5、6、9，每点一次。所有历史都付得起这四次搭配。

| 历史 | 点 3 的深度 | 点 5 | 点 6 | 点 9 | 造齐的深度 | 十二层内的结果 |
|---|---:|---:|---:|---:|---:|---|
| R00 | 1 | 1 | 5 | 4 | 12 | 通过 |
| R01 | 1 | 3 | 5 | 6 | 14 | 点 9 晚两层 |
| R02 | 1 | 3 | 6 | 5 | 13 | 点 9 晚一层 |
| R03 | 1 | 1 | 3 | 4 | 12 | 通过 |
| R04 | 3 | 1 | 3 | 5 | 13 | 点 3、9 各晚一层 |
| R05 | 1 | 1 | 5 | 4 | 12 | 通过 |
| **这套新增规则要求的最晚层** | **2** | **3** | **6** | **4** | | |

计算方法很直接。沿新增门逆序，记 h(v) 为从点 v 出发、只经过新增门的最长路径长度。对任一门 N(a,b)→c，用 1+h(c) 更新 a 和 b 的最大值。旧点的生成深度记为 d(v)。冻结的旧图深度和各入口 d(v)+h(v) 的最大值共同决定全表深度，因为每条新增路径都从一个旧点或 z 出发。给定上限 D，每个入口最迟应在 D−h(v) 层就绪。这是对**固定后续规则**的精确检查。对尚未出现的需求，h(v) 仍未知。

我还取了六套各用四次跨接的方案，对每套新增部分尝试四个旧输入行的 24 种置换。保留 z 的取值顺序和旧历史，重新排序每门的两个父值，核对变换后的出口额度、深度和全部规则。144 次尝试中，能在 12 层内接入 0、1、2、3、4 张历史的次数依次为 112、8、16、6、2。直接复用六份原方案，最好为 3/6。允许上述置换后，最好为 4/6。

这些尝试可能产生重复方案。这是解封后的迁移对照，不计入盲测。它没有穷尽所有 239 条规则的组合，不能排除通用方案。

## 3　唯一写法与唯一可推导性

在首张冻结表的前 55 条规则完全相同的条件下，我把下面两个选择分别放到第 56 条，再实际补成两张完整表。这里的数字指三元真值编号。

| 第 56 条 | 结果 | 完整深度 | 最大单源路径数 |
|---|---:|---:|---:|
| N(81,203) | 190 | 8 | 21 |
| N(81,199) | 190 | 9 | 21 |

两对的父深度都是 4，剩余搭档数都是 4 和 3，父真值中 1 的个数都是 3 和 5，共同输出 1 的行数均为 2，依赖与输入置换对称性也相同。原表第 176 条选了前者。另一条采用交付包的三处替代定义，按依赖顺序重排尚未发布的部分。两条都能完成，且对已发布的 55 条没有任何修改。

这说明可以通过发布规则固定唯一写法。要从本轮这组性质直接推出作者会选哪一个，还缺少信息。两个候选在完整深度上已有差异，可以把深度作为额外选择条件，但这一例不足以说明深度总能打破并列。

另有三项统计需要分开理解。刚冻结 k=4 旧表时，可立刻新增的搭配有 15 种。允许以后补齐父点，能出现在某个完整扩展中的搭配有 26,635 种。具体版本只会选 239 种。沿首张表逐步冻结，在两父首次同时可用时，有 4,738 个局部候选。全部按该版本放行会多放 4,499 个。本轮保守性质判定只识别 152/239，误拒 87 个，误放为零。该比例只适用于这组特征和判定方案。

## 4　在线生长确实可能提前卡死

我逐条核对了 270 次主试验与 42 次附加试验中的 24,059 个新增门。每个成功请求内新建的辅助门都能从当次目标沿依赖找回。主试验完成 31 次，均为 k=4。k=3 离线能完成，五种在线策略在共 90 次主试验中均未完成。这些停机记录不能证明任意在线算法都会失败。

**最短的解释来自第 5 个请求。** 依次请求真值 253、254、242、206、194、2。前四步之后，253 只剩一个搭档名额。直接取 N(63,253) 得 194 会耗尽该名额。独立枚举所有满足 a≤b 的父对，产生 2 只有 (253,253) 和 (253,255)，两条都被堵死。若先用 N(170,195) 造出 125，改由 N(63,125) 产生 194，就能保留 253 自配的机会，最终八层造齐。这给“每次都取最近的一步”提供了一个可复放的反例。

## 5　盲测与修改成本

| 项目 | 复算结果 | 结论边界 |
|---|---|---|
| 隐去一条定义 | 88 个首选均合法，58 个命中原规则，仅 16 题唯一 | 另外 72 题共命中 42 题。可行性不能替代还原原作者 |
| 每表隐去四个行为 | 265/288 个位置命中，219 个在公开约束下唯一 | 72 组中 61 组全中，43 组唯一。每题能从全集推出缺的四个值，再由已知父点约束它们的分配 |
| 先提预留方案，再分别扩展 | 建议 6/6，余量优先 4/6，训练频率 3/6，随机 1/6，编号消元 0/6 | 六个样本，允许分别构造。事后把总额度固定为四次，建议仍为 6/6 |
| 修改固定结果行序的 k=4 旧表 | 枚举 1,716 张，39 张有余额支持全部 12 对，最少改三条，三改只有一张 | 十二对各自可扩展。我逐一核验了十二条分支，它们不能合并成同一张表 |

脚本重算了 D1 每题的全部父对、D2 每题至多 24 种分配，并核对每个候选集。答案承诺、可见输入、预测、解封记录的散列链和记录顺序一致。包内预测器重放及隔离检查通过。未见公开输入夹带隐藏编号的证据。同机记录缺少外部时间戳，无法据此证明提交者从未看过答案。

## 6　复验范围与留项

受验文件为 `Capability-Lab-v0.5.zip`，SHA-256 为 `04233d39affc80f7065ee3173e91915edf4b09685369c2122a8b0674b99a4d30`。任务书、v0.4 基线和 18 份输入与任务包逐字节相同。新目录解压，验收前后清单均为 591 项通过。

- **包内验证器。** Windows、Python 3.13.17。Linux 的 resource 模块在本机不可用，复验时从包外为内存统计返回 −1，未验峰值内存。开启 UTF-8 后执行 `python -B verify/replay.py --full --jobs 4`，29/31 通过。另两项读取 `N(z,y)` 的正确输出 18 时，把 Windows 的 CRLF 与 LF 判作不同。仅在内存中让成功输出比对接受两种换行，重跑 `verify/growth.py --deep --cli` 和 `-O verify/growth.py --cli` 均通过。原版 Windows 一键命令仍有兼容问题。未在 Linux 另跑一次。
- **独立复算。** 附录脚本不导入项目模块。四份固定历史整数证书共复核 316,071 个门与层号组合。另查旧表穷举、主表、在线记录、两条续接、盲测和跨历史复用。三跨接的分组排除、无冻结 k=2 的全局界、26,635 个候选的逐项完成见证和 DAG 解析器变异主要依赖包内独立验证器。本次没有重新运行数值求解器、进行新一轮盲测或逐页操作离线演示。
- **仍待判定。** k=3 的八层、k=2 的 16 至 38 层，以及任意未知需求下的长期可扩展性。没有依据把二元到三元的有限结论外推为通用语言定律。

**建议先把“最晚可用层”写入下一轮预留试验。** 固定出口数、跨接次数、搭档上限与深度预算，对比只看信息区分度、再看余量、再看就绪深度。预先锁定规则能否重新合成，分别统计共用规则和各自重建的成绩。

## 附录　独立复核脚本

将下方代码保存为交付目录外的 `audit_v05.py`，从解压后的项目根目录执行 `python -B ../audit_v05.py`。只用 Python 标准库。脚本使用断言，会拒绝优化模式。运行结束应显示 `ALL CHECKS PASSED`。请保持发行目录干净，否则原包的清单检查会报告额外文件。

```python
"""Independent audit. Run from the unpacked project, using Python 3.11+."""
import csv, json, hashlib, sys
from pathlib import Path
from itertools import combinations, combinations_with_replacement as pairs, permutations, product
from collections import Counter, defaultdict
if not __debug__: raise RuntimeError("This audit needs assertions. Run without -O.")
def read(n): return json.loads(Path(n).read_bytes())
def csvrows(n):
    with open(n,encoding="utf-8-sig",newline="") as fh: yield from csv.DictReader(fh)
def digest(n): return hashlib.sha256(Path(n).read_bytes()).hexdigest()
def nand(a,b):
    return sum((not ((a>>i)&1 and (b>>i)&1)) << i for i in range(8))
L=[sum(3<<(2*i) for i in range(4) if (v>>i)&1) for v in range(16)]
old=set(L)
def lift(rows): return [[L[a],L[b],L[c]] for a,b,c in rows]
base=defaultdict(list)
for r in csvrows('inputs/v03/rules.csv'):
    base[int(r['partner_bound'])].append([int(r[x]) for x in 'abc'])
trees={(int(r['partner_bound']),L[int(r['slot'])]):r['expression'] for r in csvrows('inputs/v03/strict.csv')}
assert len(trees)==48
def check(rows,k,limit,quota,prior=None,full=True):
    assert rows[:14]==lift(prior if prior is not None else base[k])
    depth={240:0,204:0,170:0}
    paths={x:tuple(int(i==x) for i in depth) for x in depth}
    length={x:1 for x in depth}
    used=Counter()
    cross=[0]*16
    terms={240:'x',204:'y'}
    for j,(a,b,c) in enumerate(rows):
        assert all(type(v) is int and 0<=v<=255 for v in (a,b,c))
        assert a<=b and c not in depth and c==nand(a,b)
        depth[c]=1+max(depth[a],depth[b])
        paths[c]=tuple(sum(paths[f][i] for f in {a,b}) for i in range(3))
        length[c]=4+length[a]+length[b]
        used.update({a,b})
        if j<14:
            assert c in old
            terms[c]=f'N({terms[a]},{terms[b]})'
            if j==13:
                assert set(terms)==old and len(quota)==16
                assert all(0<=q<=k-used[L[i]] for i,q in enumerate(quota))
        else:
            assert c not in old
            for v in {a,b}&old: cross[L.index(v)]+=1
    assert max(used.values())<=k and (limit is None or max(depth.values())<=limit)
    assert all(u<=v for u,v in zip(cross,quota))
    if full: assert set(depth)==set(range(256))
    stat=dict(D=max(depth.values()),p=max(map(max,paths.values())),actual_k=max(used.values()),
              actual_exits=sum(x>0 for x in cross),crossings=sum(cross),size=len(depth),
              max_tree_bytes=max(length.values()),tree_fit=sum(v<=4096 and depth[t]<=64 for t,v in length.items()))
    return stat,cross,terms,used,depth

index={r['id']:r for r in csvrows('data/audit/index.csv')}
tables={f.stem:read(f) for f in Path('data/tables').glob('*.json')}
assert len(tables)==19 and tables.keys()==index.keys()
for name,t in tables.items():
    h=t['old_k']
    stat,cross,terms,_,_=check(t['rules'],t['k'],t['D'],t['quota'],base[h])
    assert all(terms[v]==trees[h,v] for v in old)
    assert all(int(index[name][k])==v for k,v in stat.items()),(name,stat)
    legal={(a,b):c for a,b,c in t['rules']}
    legacy={(a,b):c for a,b,c in lift(base[h])}
    assert sum((a,b) in legal for a,b in product(range(256),repeat=2))==253
    assert all(legal.get(ab)==legacy.get(ab) for ab in product(old,repeat=2))
print('tables',len(tables),'D/p/exit/contact and tree metrics OK')
def separates(S):
    return len({tuple((v>>i)&1 for v in S) for i in range(4)})==4
good=[ab for ab in combinations(range(16),2) if separates(ab)]
assert len(good)==12
def history(k):
    _,_,_,used,d=check(lift(base[k]),k,None,[0]*16,full=False)
    return {v:k-used[v] for v in old},d
for k in (4,3,2):
    q,_=history(k)
    print(k,'viable pairs under double-charge minimum',[(a,b) for a,b in good if min(q[L[a]],q[L[b]])>=2])

# Price certificates. Compute relaxed earliest levels from scratch by synchronous closure.
for f in sorted(Path('data/bounds').glob('k*d*.json')):
    z=read(f)
    k,D,scale,P=(z[s] for s in ('k','D','L','prices'))
    q,d=history(k)
    assert len(P)==256 and type(scale) is int and scale>0
    for v in range(256):
        if v in old:
            assert type(P[v]) is int and P[v]>=0
        else:
            u,C,I=P[v]
            assert type(u) is int and u>=0
            for seq in (C,I):
                assert len(seq)==D and all(type(x) is int and x>=0 for x in seq)
                assert seq==sorted(seq,reverse=True)
                seq.append(0)
    tested=0
    for j in range(D):
        active=[v for v in d if d[v]<=j and q.get(v,1)]
        for a,b in pairs(active,2):
            c=255^(a&b)
            if c in old or c==170: continue
            d.setdefault(c,j+1)
            if a!=b and (a&b) in (a,b): continue
            def cost(v): return P[v] if v in old else P[v][1][j]
            score=P[c][0]+cost(a)-k*P[c][1][j+1]
            score+=P[a][2][j] if a==b else cost(b)-P[c][2][j+1]
            assert score>=scale,(f,j,a,b,c)
            tested+=1
    total=17*scale+sum(q[v]*P[v] for v in old)+k*P[170][1][0]+P[170][2][0]
    total+=sum(P[v][0] for v in range(256) if v not in old and v!=170)
    assert total==z['total'] and total//scale<256
    print('price',k,D,tested,total//scale)

# Fixed result order. Enumerate all legal old histories and minimum cost to support every pair.
supports=Counter()
def visit(rows,seen,left,changes):
    if len(rows)==14:
        supports[all(min(left[x],left[y])>=2 for x,y in good),changes]+=1
        return
    a,b,c=base[4][len(rows)]
    for u,v in pairs(sorted(seen),2):
        if 15^(u&v)!=c or min(left[u],left[v])==0: continue
        for x in {u,v}: left[x]-=1
        visit(rows+[(u,v,c)],seen|{c},left,changes+int((a,b)!=(u,v)))
        for x in {u,v}: left[x]+=1
visit([],{10,12},[4]*16,0)
hist=Counter({n:v for (ok,n),v in supports.items() if ok})
print('fixed order',sum(supports.values()),sum(hist.values()),min(hist),hist[min(hist)])
u=read('data/repair/universal_history.json')['rules'][:14]
prior=[[L.index(v) for v in row] for row in u]
assert sum(a!=b for a,b in zip(base[4],prior))==3
branches=set()
for f in Path('data/repair/universal').glob('*.json'):
    t=read(f)
    st,cross,*_=check(t['rules'],4,12,t['quota'],prior)
    branches.add(tuple(i for i,v in enumerate(cross) if v))
assert branches==set(good)
print('universal repair branches',len(branches))

# Walk published steps. Reject any new gate that is not a prerequisite of this request.
for group in ('trials','extra'):
    count=Counter()
    wins=Counter()
    totalsteps=0
    for line in Path('data/online/'+group+'.jsonl').read_text().splitlines():
        t=json.loads(line)
        s=t['summary']
        k=s['k']
        rows=[r[:3] for r in t['steps']]
        stat,cross,*_=check(lift(base[k])+rows,k,12,t['quota'],full=False)
        assert stat['size']==s['coverage'] and stat['D']==s['D'] and cross==t['spent']
        seen=old|{170}
        cursor=met=0
        for i,(target,tag,work,num) in enumerate(t['events']):
            if tag=='already':
                assert target in seen and not num
            elif tag in ('direct','plan'):
                chunk=rows[cursor:cursor+num]
                assert num and len(chunk)==num and chunk[-1][2]==target
                required={target}
                for a,b,c in reversed(chunk):
                    assert c in required
                    required.remove(c)
                    required.update({a,b})
                assert required<=seen
                seen.update(c for a,b,c in chunk)
                cursor+=num
            else:
                assert target not in seen and not num and i+1==len(t['events'])
                assert s['blocked']==target and tag==s['stop']
                break
            met+=1
        assert cursor==len(rows)==s['added'] and met==s['met']
        success=len(seen)==256
        assert success==(s['stop']=='complete')
        key=(k,s['policy']) if group=='trials' else (s['cap'],s['order'].startswith('stress'))
        count[key]+=1
        wins[key]+=int(success)
        totalsteps+=cursor
    print(group,sum(count.values()),totalsteps,'steps',sum(wins.values()),'complete',[(k,v,count[k]) for k,v in wins.items() if v])
dead=read('data/online/deadlock.json')
d=dead['rules']
save=tables['online']['rules']
assert d[:18]==save[:18] and d[18]==[63,253,194]
_,_,_,used,_=check(d,4,12,dead['quota'],full=False)
assert used[253]==4
print('only producers of 2',[(a,b) for a,b in pairs(range(256),2) if nand(a,b)==2], 'alternative',save[18:21])

# Candidate timing and a pair of equal-feature choices.
initial=list(csvrows('data/eligibility/initial/labels.csv'))
assert len(initial)==len({(x['a'],x['b']) for x in initial})==65536
q,dep=history(4)
for r in initial:
    a,b,c=map(int,(r['a'],r['b'],r['c']))
    valid=a<=b and bool(q.get(a,1)) and bool(q.get(b,1)) and c not in old|{170}
    assert nand(a,b)==c and int(r['local_now'])==(valid and a in dep and b in dep)
    assert int(r['possible'])==(valid and min(a.bit_count(),b.bit_count())>=2)
print('initial',*[sum(int(r[x]) for r in initial) for x in ('local_now','possible','selected')])
del initial
counts=Counter()
w=[]
for r in csvrows('data/eligibility/first/candidates.csv'):
    counts.update({k:int(r[k]) for k in ('local','possible','selected','mandatory')})
    if r['a']=='81' and r['b'] in ('203','199'): w.append(r)
assert len(w)==2
print('first',dict(counts),'different fields',[(k,w[0][k],w[1][k]) for k in w[0] if w[0][k]!=w[1][k]])

# Check the locally recorded commitments.
B=Path('data/blind')
def bl(name): return read(B/(name+'.json'))
def sha(name): return digest(B/(name+'.json'))
a,p,o=map(bl,('answer_commit','prediction_commit','open'))
assert a['lock']==sha('blind_lock') and p['previous']==sha('answer_commit') and o['previous']==sha('prediction_commit')
assert a['answer']==o['answer']==sha('answer') and p['prediction']==o['prediction']==sha('predictions')
assert p['input']==sha('visible') and a['time_ns']<p['time_ns']<o['time_ns']
assert all(digest(f)==h for f,h in bl('blind_lock')['files'].items())
V,P,A=bl('visible'),bl('predictions'),bl('answer')['answers']

# D1: enumerate all legal parent pairs and require 12-round reachability.
count=Counter()
for r in V['D1']:
    key=r['id']
    n=r['n']
    M=1<<(1<<n)
    src={10,12} if n==2 else {170,204,240}
    target=r['target']
    answer=A['D1'][key]['rule']
    assert answer[2]==target
    used=Counter()
    for a,b,c in r['rest']:
        assert M-1-(a&b)==c
        used.update({a,b})
    poss=set()
    for a,b in pairs(range(M),2):
        if M-1-(a&b)!=target or max(used[a],used[b])>=4: continue
        pool=src.copy()
        gates=r['rest']+[[a,b,target]]
        for _ in range(12):
            nxt=pool|{z for x,y,z in gates if x in pool and y in pool}
            if nxt==pool: break
            pool=nxt
        if len(pool)==M: poss.add((a,b))
    proposal=P['D1'][key]['proposal']
    assert poss==set(map(tuple,proposal['values'])) and tuple(answer[:2]) in poss and tuple(proposal['top']) in poss
    count.update(total=1,unique=int(len(poss)==1),correct=int(proposal['top']==answer[:2]),candidates=len(poss))
print('D1',dict(count))

# D2: enumerate all 4! assignments without consulting the original tables.
count=Counter()
for r in V['D2']:
    key=r['id']
    M=1<<(1<<r['n'])
    known=set(r['public'].values())
    names=sorted(r['hints'])
    missing=set(range(M))-known
    assert len(names)==len(missing)==4
    sets=[{M-1-(r['public'][r['hints'][h]]&q) for q in known} for h in names]
    options={x for x in permutations(missing) if all(t in s for t,s in zip(x,sets))}
    pred=[P['D2'][key]['predictions'][h]['proposal'] for h in names]
    answer=tuple(A['D2'][key]['hidden'][h] for h in names)
    top=tuple(p['top'] for p in pred)
    assert top in options and answer in options
    count.update(groups=1,fixed=int(len(options)==1),hits=int(top==answer))
    for i,p in enumerate(pred):
        domain={x[i] for x in options}
        assert domain==set(p['values'])
        count.update(total=1,unique=int(len(domain)==1),correct=int(top[i]==answer[i]))
print('D2',dict(count))

# D3: confirm each reported complete reserve plan against its own historical rules.
records={r['id']:r for r in bl('reserve')}
wins=Counter()
trials=Counter()
for r in csvrows('data/forecast.csv'):
    i=r['id']
    name,method=i.split('_',1)
    one=method.startswith('one_')
    record=records[name]
    assert record['old']==bl('reserve_input')['test'][int(name[1:])]
    quota=record['quota'][method.removeprefix('one_')]
    if one: quota=[int(v>0) for v in quota]
    assert sum(quota)==int(r['submitted_budget'])
    trials[method]+=1
    if int(r['complete']):
        t=read(Path('data','equal4' if one else 'holdout',i+'.json'))
        st,*_=check(t['rules'],4,12,quota,record['old'])
        assert quota==t['quota'] and st['crossings']==int(r['real_contacts']) and st['D']==int(r['depth'])
        wins[method]+=1
print('D3',[(k,wins[k],trials[k]) for k in sorted(trials)])


# Post-hoc controls. They cannot be scored as blind predictions.
f=tables['first']
orig=f['rules']
patch={c:[a,b,c] for a,b,c in read('data/eligibility/first/examples.json')['earliest_same_goal']['alternative_proof'][1]}
for change in (False,True):
    order=orig[:55]+[patch[190] if change else [81,203,190]]
    waiting=[patch.get(row[2],row) if change else row for row in orig[55:] if row[2]!=190]
    while waiting:
        known={170,204,240}|{c for a,b,c in order}
        ready=[r for r in waiting if set(r[:2])<=known]
        assert ready
        order+=ready
        waiting=[r for r in waiting if r not in ready]
    st,*_=check(order,4,12,f['quota'])
    print('after 55, next',order[55],st['D'],st['p'])

common={3,5,6,9}
unit=[int(x in common) for x in range(16)]
for f in sorted(Path('data/equal4').glob('*_one_proposal.json')):
    table=read(f)
    if table['quota']!=unit: continue
    suffix=table['rules'][14:]
    results=[]
    for rid,record in records.items():
        assert all(v<=q for v,q in zip(unit,record['quota']['all']))
        st,cross,*_=check(lift(record['old'])+suffix,4,None,unit,record['old'])
        assert cross==unit
        results.append((rid,st['D'],st['p'],st['max_tree_bytes']))
    print('shared suffix',f.name,results)

# Permute the four old input rows only in copied suffixes, keeping z ordering.
# This changes the port identities. The original 14 gate history is NEVER permuted.
census=Counter()
coverage=defaultdict(set)
for f in sorted(Path('data/equal4').glob('*_one_proposal.json')):
    table=read(f)
    best=[]
    for pi in permutations(range(4)):
        convert=[sum(((v>>(2*i))&3)<<(2*pi[i]) for i in range(4)) for v in range(256)]
        suffix=[[convert[v] for v in row] for row in table['rules'][14:]]
        suffix=[[min(a,b),max(a,b),c] for a,b,c in suffix]
        ports=sorted({L.index(v) for a,b,c in suffix for v in (a,b) if v in old})
        assert len(ports)==4
        quota=[int(i in ports) for i in range(16)]
        result=[]
        for rid,record in records.items():
            if any(v>q for v,q in zip(quota,record['quota']['all'])):
                result.append(None)
                continue
            st,cross,*_=check(lift(record['old'])+suffix,4,None,quota,record['old'])
            assert cross==quota
            result.append(st['D'])
        wins=sum(x is not None and x<=12 for x in result)
        census[wins]+=1
        coverage[tuple(ports)].update(i for i,x in enumerate(result) if x is not None and x<=12)
        if pi==(0,1,2,3): print('identity',f.stem,ports,result,wins)
        best.append((wins,pi,ports,result))
    print('best',f.stem,max(best))
print('posthoc histogram',sorted(census.items()))
print('pooled by port set',[(key,sorted(val)) for key,val in coverage.items() if val])

# Latest usable depth for each inherited operand in a fixed suffix
suffix=read('data/equal4/R00_one_proposal.json')['rules'][14:]
tail=Counter()
for a,b,c in reversed(suffix):
    for v in {a,b}: tail[v]=max(tail[v],tail[c]+1)
sources=[L[v] for v in sorted(common)]+[170]
print('offered depths in order 3/5/6/9/z',[12-tail[v] for v in sources])
for rid,r in records.items():
    _,_,_,_,d=check(lift(r['old']),4,None,unit,r['old'],False)
    st,*_=check(lift(r['old'])+suffix,4,None,unit,r['old'])
    assert st['D']==max(max(d.values()),max(d[v]+tail[v] for v in sources))
    print(rid,[d[v] for v in sources],st['D'])
print('ALL CHECKS PASSED')
```
