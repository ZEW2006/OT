# Capability Order R1　独立复核与主线对照

2026 年 12 月 26 日　｜　布尔能力的排序、分族与连接资格

**本次独立复核通过的部分包括主要计数、三元连接界限、周期与缺失预测的计分。** 我另将上一轮的全表评分应用到 R1 穷举的 2,424 张二元表上。三组约束中有两组出现了无法单靠输入换名解释的并列。这个反例足以结束“这套评分是否总能给出唯一具体定义”的检验。

**对设计最重要的结果**　只从三个投影出发、只用二输入 NAND 时，若每个能力都要达到各自的最小生成深度，搭档上限至少是 15，且 15 可以达到。若要保留每点至多 4 个搭档的要求，就得允许部分能力的定义比各自最浅的构造更深。每点一个固定身份、发布后只接受一条定义，仍可保留。

## 一　“不可绕路”有两种读法

在这里，深度指从源到该点的最长依赖链中的门数。给定一个能力，遍历所有合法表达式后取最小深度。这个指标不同于某两个顶点之间的最短路径长度，也不同于门的总数。

| 要求 | 复核结果 |
|---|---|
| 每个结果都使用本身最浅的定义 | 三元至少要 15 个搭档名额，有完整构造达到 |
| 每点仅保留一条定义，同时把整张表的最大深度压低 | v0.5 冻结的 k=4 旧表能在 6 层内完成，旧定义不变 |
| 要求每个点最浅，同时每点最多 4 个搭档 | 三元已被排除，调整排序无法解决 |

**为什么是 15？** 无限制逐层闭包从第 0 层到第 5 层新产生 3、6、22、99、72、54 个行为。列出所有能在各自最早层产生结果的父对，共 3,269 对。有 79 个目标只有一对可选。只计算这些必选门，三元真值编号 63、95、119 的搭档数就都达到了 15。这里的三个编号表示 NAND(x,y)、NAND(x,z)、NAND(y,z)。它们都在第一层，许多后续能力希望尽早使用它们。该排除只依赖必选门，无须假定随机抽样能覆盖所有表。

我另核了 R1 的 15 名额见证和两个三元条件下的全部 32,896 对。逐点最浅且搭档上限为 15 时，可出现在某张完整表中的有 3,131 对。只限制全表深度不超过 6、取消搭档上限时，有 25,734 对。两组都不能直接用作 k=4、深度 6 的许可清单。

**跨包复算。** 对 v0.5 的 k4d6，按 256 个位置逐个比较实际深度和无搭档限制时的最小深度，包含三个源。

| 多出的层数 | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| 位置数 | 81 | 79 | 53 | 38 | 5 |

有 175 个位置比单独构造时更深。175 是这张具体表的实测数，尚未证明是所有 k=4 表的下界。

## 二　上一轮的全表评分还需要再做一次吗？

这部分是本次用 R1 数据增加的事后检验。沿用 v0.5 外审的优先级，依次最小化最大深度、全表深度总和、各点分别完全展开后的树门数总和。同一结果不同时保留多条规则，自配算一个搭档，计算树长时两支都计。表的行顺序和 NAND 双亲左右顺序不影响评分。

| 搭档上限 / 深度上限 | 全部合法表 | 按深度总和筛完 | 再按展开门数筛完 | 合并 x、y 换名后的最优类数 | 最优三项得分 |
|---|---:|---:|---:|---:|---|
| 2 / 6 | 29 | 8 | 1 | 1 | (6, 44, 118) |
| 3 / 4 | 2,275 | 7 | 7 | 4 | (4, 33, 56) |
| 4 / 3 | 120 | 64 | 32 | 16 | (3, 31, 46) |

三组内的最大深度都恰等于各自上限，第一项没有继续筛掉任何表。包内独立检查器重新枚举了三组完整集合。附录脚本逐图验证真值、无环、深度、配额与评分，并检查互换输入后仍在同一集合。

**最容易手查的反例。** 在 3 / 4 组，编号为 221 和 223 的两表只有恒真 15 的定义不同。前者用 N(3,8)，后者用 N(7,8)。两者得分完全一致。交换 x、y 会把 3 换成 5，7 和 8 都保持不变，因此这个分歧不能靠换名消除。这里用编号只为找到原始记录。

**为什么 4 / 3 组连一张对称表也没有？** 要造恒假，只能把恒真与自身配对。全表最多三层，所以恒真最晚要在第二层出现。第一层结束时只可能有 x、y、非 x、非 y、NAND(x,y)。其中真集不相交的父对只有 x 与非 x，或 y 与非 y。恒真不因交换输入而改变，两种定义却被互换。只准一个定义时，必须择一。这个论证针对从头构造且不赋予任何输入优先地位的情形。

因此，前一轮 364 种局部修复恰有一个获胜者的结果仍然成立。把这套评分推广成普遍唯一性定律的猜想已经被反例排除。仍值得保留的问题是，面对并列，能否先比较哪些选法更能容纳未来需求。

## 三　“元素周期表”的类比能保留多少

把仅相差输入变量置换的函数归为一个结构族。下表的宽度指按真集包含比较时，最多有多少个族两两不可比较。配对一列计允许同族自配的无序族对。若只知道两个族，不知道端口如何对应，改变相对配准有时会得到不同结果族。

| 输入数 | 带角色的函数 | 结构族 | 包含偏序宽度 | 结果族可能改变的族对 / 全部族对 |
|---|---:|---:|---:|---:|
| 1 | 4 | 4 | 2 | 0 / 10 |
| 2 | 16 | 12 | 4 | 10 / 78 |
| 3 | 256 | 80 | 20 | 1,888 / 3,240 |
| 4 | 65,536 | 3,984 | 730 | 7,733,832 / 7,938,120 |

四元约 97.43% 的族对存在这类歧义。分母是所有结构族对，未按使用频率加权。简单例子是 x 和 y 属于同一个投影族，N(x,x) 只依赖一个输入，N(x,y) 却依赖两个。两个父都写成“投影”就丢掉了这个差别。

在给定真集包含关系、空集取 0、每跨过一条直接覆盖边增加 1 的约定下，输出为真的行数给出自然层号。四元第 8 层有 730 个族，任何两个都不可比较。独立检查覆盖边并核对 730 条不相交链完整覆盖了所有族，从两端确定了宽度。可以强制把它们排成一列，但这种先后需要额外依据。

有一个能证明的隔层规律。若某个输入对函数完全不起作用，真值必成对重复，所以真行数是偶数。反过来，任一偶数重量层都能从少一个输入的函数复制得到至少一个这样的成员。偶数层有这类成员，并不表示这一层的每一个函数都忽略了输入。

对另一个目标，即平均最短证书长度，69 个可从三元迁移到四元的周期模板在主留出集上的平均增益均为负。这里的证书是为保证当前输出不变所需固定的输入。独立检查通过了锁定的评分口径。结果只排除了所测模板在此目标上的正增益。

## 四　预测能力和证据边界

四元共有 65,536 个等权函数。只观察原点和四个相邻输入行后，增加切边数，最大敏感度的期望命中为 44,458/65,536。若增加真行数，命中为 40,112/65,536，前者高约 6.63 个百分点。换成预测最后一行，前者为 35,624 次，后者为 40,832 次。两种特征的优劣会随任务改变。把五行、切边数和真行数都给出，也只有 172 个函数能被唯一确定。切边数和真行数需要掌握全表的人提供，不能从五次探测直接取得。

无深度、无搭档上限的情形另有精确计数。对 n≥2，只有正投影作源，令 m 为输入行数、M 为全部函数数，w 为真行数，q 为该函数覆盖的完整坐标零面数。w 至少为 2 时，所有合法表中可能搭档的并集大小为 M−1−w−q·2^(m−w)。w 为 0 时为零，w 为 1 时为 M/2−1。我核对了二至四元逐项计数。它预测的是可能搭档的数量，无法指定某一版实际采用的连接。

## 五　复验清单

- 原件 `Capability-Order-R1-Results.zip` 的 SHA-256 为 `3a8f7d1766928967508b24a01902b0606901a167662046617a5b0e09da22c415`。ZIP 成员 CRC 通过，清单 263 项通过。原计划包 21 个成员与交付件对应文件逐字节相同。
- 在 Windows、Python 3.13.17、独立目录 NumPy 2.3.5 下，重跑 `verify.py --hashes`、`checks/claims.py`、`connection/check.py`、`connection/negative.py`、`period/check.py` 和 `missing/check.py`。均通过。连接检查拒绝六种篡改，缺失检查拒绝四种内存篡改。无外部时间戳，复算不新增盲测证据。
- 独立脚本逐项复算一至四元 65,812 个函数的主要结构属性、置换族和覆盖关系，以门见证和所有父对的不等式核验四类成本。另查 128 张三元表、两种可行连接集合、全部二元表评分和缺失统计。附录只需要标准库和 NumPy，不导入交付件的计算模块。
- 用离线 Chrome 159 直接从本地打开图谱，核查输入交换、45 组排序排列及单调性、四种揭晓方案的候选总数和一次实际揭晓。未观测到外部请求或页面错误。15 页 PDF 可提取文字。没有核对每个排版细节。
- 本机没有现成的 Linux 环境和 g++。本次没有从零重编 C++ 并逐字节重建整份分发包，也未重新生成 PDF。上述通过范围限于已列项目。没有把 R1 材料提交给外部模型。

## 附录　独立复核代码

保存为解压目录 R1 之外的 `order_audit.py`，从 R1 根目录运行 `python -B ../order_audit.py`。如需跨包深度对照，在命令最后加上原始 v0.5 ZIP 的路径。脚本需要 NumPy，建议使用 2.3.5。未提供这个可选参数时只检查 R1。包内的原始枚举和预测协议还需用第五节所列入口单独重放。

```python
"""Run from the unzipped R1 directory with Python 3.11+ (without -O)."""
import csv, json, sys
from pathlib import Path
from collections import Counter,defaultdict
from itertools import product,permutations,combinations_with_replacement
if not __debug__: raise RuntimeError("Run without -O")
def rows(path):
    with open(path,encoding="utf-8-sig",newline="") as f:
        yield from csv.DictReader(f)
def swap(v):
    return (v&9)|((v&2)<<1)|((v&4)>>1)
def rename(G):
    return tuple(sorted((swap(c),*sorted((swap(a),swap(b)))) for c,a,b in G))
def check(G,n,k,H):
    M=(1<<(1<<n))-1
    sources={10,12} if n==2 else {170,204,240}
    assert len(G)==M+1-n and {c for c,a,b in G}==set(range(M+1))-sources
    depth=dict.fromkeys(sources,0)
    size=dict.fromkeys(sources,0)
    used=Counter()
    todo=list(G)
    while todo:
        ready=[r for r in todo if r[1] in depth and r[2] in depth]
        assert ready
        for c,a,b in ready:
            assert 0<=a<=b<=M and M^(a&b)==c
            used.update({a,b})
            depth[c]=1+max(depth[a],depth[b])
            size[c]=1+size[a]+size[b]
            todo.remove((c,a,b))
    assert max(used.values())<=k and max(depth.values())<=H
    return (max(depth.values()),sum(depth.values()),sum(size.values())),depth,used
B=defaultdict(dict)
for r in rows('connection/data/binary_maps.csv'):
    g=tuple((int(field[8:]),*map(int,v.split('-'))) for field,v in r.items() if field.startswith("parents_"))
    k,H=int(r['K']),int(r['H'])
    score,_,_=check(g,2,k,H)
    assert g not in B[k,H]
    B[k,H][g]=(score,int(r['index']))
for (k,H),allmaps in sorted(B.items()):
    assert all(rename(g) in allmaps and allmaps[rename(g)][0]==s for g,(s,i) in allmaps.items())
    best=min(sc for sc,_ in allmaps.values())
    win=[g for g,(sc,i) in allmaps.items() if sc==best]
    canon={min(g,rename(g)) for g in win}
    common=set.intersection(*(set(g) for g in win))
    print('k,D',k,H,'maps',len(allmaps),'fixed',sum(g==rename(g) for g in allmaps),
          'best',best,'counts',[sum(sc[:t]==best[:t] for sc,i in allmaps.values()) for t in (1,2,3)],
          'orbits',len(canon),'shared',len(common),'indices',[allmaps[g][1] for g in win][:20])
    print('winner varying slots',sorted({c for c,a,b in win[0]}-{c for c,a,b in common}))
    for g in sorted(canon)[:2]: print('index',allmaps[g][1],sorted(set(g)-common))
import numpy as np
for n in range(1,5):
    m=1<<n
    M=1<<m
    U=M-1
    vals=np.arange(M,dtype=np.int32)
    feat=np.loadtxt(f'results/f{n}.csv',delimiter=',',skiprows=1,dtype=np.int32)
    assert np.array_equal(feat[:,0],vals)
    E=np.arange(m,dtype=np.int32)
    bits=(vals[:,None]>>E)&1
    W=bits.sum(axis=1)
    projections=[sum(1<<r for r in range(m) if (r>>i)&1) for i in range(n)]
    diff=np.stack([bits^bits[:,E^(1<<i)] for i in range(n)],axis=2)
    mask=(diff.any(axis=1)*(1<<np.arange(n))).sum(axis=1)
    essential=diff.any(axis=1).sum(axis=1)
    b=diff.sum(axis=(1,2))//2
    S=diff.sum(axis=2).max(axis=1)
    anf=bits.copy()
    for i in range(n):
        hi=E[E&(1<<i)!=0]
        anf[:,hi]^=anf[:,hi^(1<<i)]
    deg=(anf*np.array([i.bit_count() for i in range(m)])).max(axis=1)
    # Total and maximum lengths of minimum certificates, via constant faces.
    cert=np.full((M,m),n,dtype=np.int8)
    for fixed in sorted(range(m),key=int.bit_count):
        for v in range(m):
            if v&~fixed: continue
            sub=E[E&fixed==v]
            on=np.where(np.all(bits[:,sub]==bits[:,sub[0],None],axis=1))[0]
            cert[np.ix_(on,sub)]=np.minimum(cert[np.ix_(on,sub)],fixed.bit_count())
    rep=vals.copy()
    for perm in permutations(range(n)):
        transformed=sum(bits[:,r]<<sum(((r>>j)&1)<<perm[j] for j in range(n)) for r in range(m))
        rep=np.minimum(rep,transformed)
    orbits=np.bincount(rep,minlength=M)
    representatives=np.flatnonzero(orbits)
    for col,x in ((1,W),(2,essential),(3,b),(4,S),(5,deg),(6,orbits[rep]),(11,rep),
                  (12,cert.max(axis=1)),(13,cert.sum(axis=1)),(14,mask)):
        assert np.array_equal(feat[:,col],x),(n,col)
    edges={(int(v),int(rep[v|(1<<r)])) for v in representatives for r in range(m) if not v&(1<<r)}
    original=list(rows(f'results/covers{n}.csv'))
    assert len(original)==len(edges)
    assert {(int(t['rep']),int(t['to_rep'])) for t in original}==edges
    chains=[list(map(int,t.split())) for t in Path(f'results/chains{n}.txt').read_text().splitlines()]
    assert sorted(v for t in chains for v in t)==list(representatives)
    assert all((a,c) in edges for t in chains for a,c in zip(t,t[1:]))
    width=max(Counter(int(x).bit_count() for x in representatives).values())
    assert len(chains)==width
    assert set(W[essential<n])==set(range(0,m+1,2))
    print('n, families, covers, width, essential, c>s',n,len(representatives),len(edges),width,
          int((essential==n).sum()),int((cert.max(axis=1)>S).sum()),flush=True)
    gates=np.loadtxt(f'results/gates{n}.csv',delimiter=',',skiprows=1,dtype=np.int32)
    assert np.array_equal(gates[:,0],vals)
    # Each cost is invariant on families. A witness proves reachability.
    # The reverse inequality for every possible gate proves optimality by induction.
    for j in range(4):
        cost=feat[:,7+j]
        c,a,h=gates[:,1+3*j:4+3*j].T
        assert np.array_equal(c,cost) and np.array_equal(c,c[rep])
        assert set(vals[c==0])==set(projections+([U] if j==3 else []))
        use=vals[c>0]
        u,v=a[use],h[use]
        assert np.all((0<=u)&(u<M)&(0<=v)&(v<M))
        assert np.all(use==(U^((u|v) if j==2 else (u&v))))
        assert np.all(c[use]==1+(cost[u]+cost[v] if j==1 else np.maximum(cost[u],cost[v])))
    d,t,nor,dt=feat[:,7:11].T.copy()
    ambiguity=0
    if n>=2:
        reported=np.loadtxt(f'results/free-counts{n}.csv',skiprows=1,delimiter=',',dtype=np.int64)
        assert np.array_equal(reported[:,0],vals)
        countQ=sum(((vals|(U^v))==vals).astype(np.int64) for v in projections)
        possible=np.where(W==0,0,np.where(W==1,M//2-1,M-1-W-countQ*(1<<(m-W))))
        assert np.array_equal(reported[:,1],W) and np.array_equal(reported[:,2],countQ)
        assert np.array_equal(reported[:,3],possible)
        print('free pairs',int((possible.sum()+reported[:,4].sum())//2))
    for f in representatives:
        out=U^(f&vals)
        assert (d[out]<=1+np.maximum(d[f],d)).all()
        assert (t[out]<=1+t[f]+t).all()
        assert (dt[out]<=1+np.maximum(dt[f],dt)).all()
        assert (nor[U^(f|vals)]<=1+np.maximum(nor[f],nor)).all()
        by_first=rep[out]
        indexes=np.flatnonzero(by_first!=by_first[rep])
        ambiguity+=len(set(rep[indexes][rep[indexes]>=f]))
    print('ambiguous family pairs / possible',ambiguity,len(representatives)*(len(representatives)+1)//2)
    if n==4:
        q=bits[:,[0,1,2,4,8]]@np.array([1,2,4,8,16])
        for name,obs in [('AB',q*40+b),('AW',q*40+W),('ABW',q*1600+b*40+W)]:
            idx=np.unique(obs,return_inverse=True)[1]
            parts=np.bincount(idx)
            def hits(label):
                return np.bincount(idx*5+label,minlength=len(parts)*5).reshape(-1,5).max(axis=1).sum()
            print(name,'singleton, expected hits max sensitivity, last bit, mean size',
                  int(sum(parts==1)),int(hits(S)),int(hits(bits[:,-1])),round(sum(parts*parts)/M,3))
# Connection claims, reviewed independently from the submitted masks.
data='connection/data/'
tables=defaultdict(list)
for r in rows(data+'tables.csv'):
    tables[r['panel'],int(r['table'])].append(tuple(int(r[x]) for x in 'cab'))
assert Counter(a for a,i in tables)=={'A':64,'B':64}
source={170,204,240}
depth=dict.fromkeys(source,0)
for level in range(1,6):
    fresh={255^(a&b) for a,b in combinations_with_replacement(depth,2)}-depth.keys()
    depth.update(dict.fromkeys(fresh,level))
assert len(depth)==256
shortest=defaultdict(set)
for a,b in combinations_with_replacement(range(256),2):
    c=255^(a&b)
    if max(depth[a],depth[b])+1==depth[c]: shortest[c].add((a,b))
forced=Counter()
for choices in shortest.values():
    if len(choices)==1: forced.update(set(next(iter(choices))))
saturated={v for v in forced if forced[v]==15}
assert max(forced.values())==15 and saturated=={63,95,119}
cert=[tuple(int(r[x]) for x in 'cab') for r in rows(data+'certificate_A.csv')]
_,levels,load=check(cert,3,15,5)
assert levels==depth and {v for v in load if load[v]==15}==saturated
allowed={(a,b) for opts in shortest.values() for a,b in opts if len(opts)==1 or not {a,b}&saturated}
print('layers',sorted(Counter(depth.values()).items()),'shortest pairs',sum(map(len,shortest.values())),
      'forced targets',sum(len(x)==1 for x in shortest.values()),'forced k',max(forced.values()),
      'saturated',sorted(saturated),'A possible',len(allowed))
counts=defaultdict(Counter)
for (panel,j),g in tables.items():
    assert panel in 'AB'
    sc,levels,charges=check(g,3,15 if panel=='A' else 256,5 if panel=='A' else 6)
    if panel=='A': assert levels==depth
    counts[panel].update((a,b) for c,a,b in g)
# B feasibility via synchronously excluding each target until its forced pair can make it.
# Same target and earliest arrival give identical closures, so share those continuations.
def adv(active):
    return active|{255^(a&b) for a,b in combinations_with_replacement(active,2)}
possibleB=set()
for c in range(256):
    if c in source: continue
    levels=dict.fromkeys(source,0)
    reach=[source]
    for t in range(1,7):
        r=adv(reach[-1])-{c}
        reach.append(r)
        for a in r: levels.setdefault(a,t)
    can=set()
    for step in range(1,7):
        r=reach[step]|{c}
        for _ in range(6-step):
            if len(r)==256: break
            r=adv(r)
        if len(r)==256: can.add(step)
    for a,b in combinations_with_replacement(range(256),2):
        if 255^(a&b)==c and 1+max(levels.get(a,7),levels.get(b,7)) in can: possibleB.add((a,b))
assert len(possibleB)==25734
labels=list(rows(data+'labels.csv'))
assert len({(r['a'],r['b']) for r in labels})==len(labels)==32896
for r in labels:
    ab=int(r['a']),int(r['b'])
    for p,possible in [('A',allowed),('B',possibleB)]:
        assert int(r['E_'+p])==(ab in possible)
        assert int(r['S_'+p+'_count'])==counts[p][ab]
print('B possible',len(possibleB),'128 tables checked')
for label in ('hold4','all4'):
    scores=[float(r['G']) for r in rows('period/data/scores-'+label+'.csv') if r['G'] and r['key'] not in
            {'bits','complement','f','ports','random','shuffle'}]
    print(label,len(scores),max(scores))
    assert len(scores)==69 and max(scores)<0
# A tiny obstruction to input-symmetric tables with max depth three.
first={10,12}
first|={15^(a&b) for a,b in combinations_with_replacement(first,2)}
one=[p for p in combinations_with_replacement(sorted(first),2) if not (p[0]&p[1])]
assert one==[(3,12),(5,10)]
print('constant-1 legal by depth 2',one)
# Optional input: the separately delivered v0.5 archive.
if len(sys.argv)>1:
    import zipfile,hashlib
    f=Path(sys.argv[1])
    assert hashlib.sha256(f.read_bytes()).hexdigest()=='04233d39affc80f7065ee3173e91915edf4b09685369c2122a8b0674b99a4d30'
    with zipfile.ZipFile(f) as z:
        key,=[name for name in z.namelist() if name.endswith('/data/tables/k4d6.json')]
        records=json.loads(z.read(key))['rules']
    _,assigned,_=check([(c,a,b) for a,b,c in records],3,4,6)
    extra=Counter(assigned[v]-depth[v] for v in assigned)
    print('v0.5 extra depth',sorted(extra.items()))
    assert extra=={0:81,1:79,2:53,3:38,4:5}
print('PASS')
```
