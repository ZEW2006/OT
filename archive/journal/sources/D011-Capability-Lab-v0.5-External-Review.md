# 唯一定向性语言 v0.5　外部复审与反例复算

2026 年 12 月 26 日　｜　审查对象为 D1 盲测的解释、规范定义与搭档配额

**结论**　16/88 衡量的是给出其余所有规则后，有多少空位被现有约束唯一决定。这个数不能用来估计语言能不能做成。本轮最值得警惕的结果来自另一次复算。各点单独看都合法的选择，一起采用时会集中占用少数搭档。24 张三元表在这项压力测试里全部超额。

我向 Kimi 和 Antigravity 中的 Gemini Carbon Medium 分别发送了去身份化的问题摘要。Carbon High 收到一题解封后的二元数据，命令行返回错误，未获回答。独立桌面端在提交前失去焦点，未填写或送出提示。最终由反重力里的 Carbon Medium 评审搭档争用数据，Kimi 独立处理换名问题。没有外发压缩包、代码、整套试题或个人信息。两份意见属于对问题和论证的评审。所有下述数字由本地独立脚本从 v0.5 已解封的材料复算。未更改原实验，也未启动下一版开发。

## 一　两份外部意见与我的核对

### Gemini 建议把一次最优选择放回整张表检验

Gemini 认为，作者选了哪一条、现有约束只容许哪一条、加入统一偏好会选哪一条，三者要分开。它建议按输入换名比较等价类，再对多个位置同时挖空，检验已发布的选择能否维持。我采纳了第一项检验，见第四节。

有三处需要限定。原测验含 64 张二元表、24 张三元表，不能笼统描述为每题都固定其余 255 点。两个方案得分相差 2 不能证明别处存在同分解。Gemini 认为不对称的方案至少有 6 个不同的同分版本，实际数目还取决于有几种置换能保持表不变。如果交换两个输入后表不变，六种置换可能只给出三张不同表。下一节的证明保证在三投影完全等权的模型中至少有三张，本次实测的这一例确有六张。

Gemini 还提议把 z 设为常量再检查投影。这样会合并原本不同的位置，有时还会引入额外可用常量。这里检验旧程序兼容时，仍应按原协议逐位提升二元真值，并固定 14 条旧规则。

### Kimi 提醒先检查对称性要求

如果只看某个函数 f，可以让其补函数与自己配对得到 f。这个父对在所有保持 f 的换名下也保持不变。但补函数必须能在 f 之前造出来，同时有余量。对每个点分别给一个形式上好看的答案，无法确保整套定义没有环。

Kimi 给出 14 条二元规则。我复算确认它们恰好覆盖 16 个能力，深度 4，最多 3 个搭档，交换 x 和 y 时整张表的无序父对随结果一起变换。它还给出另一个独立例子。用 N(2,4) 得到二元恒真，提升到三元后成为 N(12,48)。交换 x 和 z，结果仍是恒真，父对却变成 {34,68}。如果要求旧定义永远不改，同时要求三输入完全对称，就会出现冲突。附录中给出含 N(2,4) 的另一张完整二元表，深度 5。两个例子各自成立。

### 我的补充证明　三个同等地位的输入存在更强限制

这是额外测试的强要求。假定只以 x、y、z 为源，没有免费常量，只用二输入 NAND，每个行为有唯一的无序父对，依赖图有限无环。再要求整张表在 x→y→z→x 的循环置换下保持一致，即每条规则换名后仍是表中对应结果的那条规则。

在以上条件下，**无法构造任何在做一次三循环置换后仍保持不变的结果**，例如恒真、恒假、三输入多数函数。

1. 假如能造出这样的能力，挑生成深度最小的一个。三个投影源均会被换走，所以它一定由某道门生成。
2. 结果不变且定义唯一，它的无序父对也必须保持不变。
3. 在一个最多只有两个成员的集合里，三循环无法非平凡地交换成员。交换两者做三次仍会交换，三循环做三次却必须回到原处。因此两个父都各自不变。
4. 两个父都比它更早生成，与最小深度矛盾。

枚举核对了三元 256 个真值和 32,896 个可自配无序父对。其中 16 个真值和 136 个父对在三循环下固定。136 对的每个成员本身都固定。二元交换只有两步，允许两个父互换，故没有同一个阻碍。

这条证明只限制“没有任何输入地位差异且必须选出唯一具体父对”的强版本。若 x、y 早已发布、z 是新加入的输入，就可以把这段历史明文纳入条件。此时应当检查**连同历史一起换名后，结果也跟着换名**。固定旧史再要求任意交换新旧输入，另加了一项很强的约束。原 v0.5 没有承诺做到这一点。

## 二　把三种偏好叠加回原来 88 个空位

这是用已知试题做的事后分析，不能算新盲测成绩。每次都让其余规则保持不动，允许重排成合法拓扑顺序。先核对原有的全部候选，再按下表从上往下累计筛选。保留所有并列项，全程不按编号裁决。

| 对一个空位施加的筛选 | 剩余候选总数 | 只剩一种选择的题数 | 原作者的选择仍在 | 唯一且恰好为原作者选择 |
|---|---:|---:|---:|---:|
| v0.5 原约束 | 600 | 16 | 88 | 16 |
| 删除可用自配替代的异父组合 | 487 | 39 | 77 | 30 |
| 再取该目标的最小生成深度 | 156 | 69 | 68 | 51 |
| 再取完全展开后 NAND 门数最少者 | 102 | 74 | 62 | 52 |

74/88 指额外偏好产生了唯一首选。只有其中 52 个正好选回原规则。这些偏好使用了其余定义，不能直接当作从空表出发的构造算法。

**第一条化简可以证明安全，但有作用域。** 若 a 与 b 逐位相与等于 a，则 N(a,b)=N(a,a)。结果仍在原位置，深度不会增加，a 把搭档 b 换成自己，b 少用一个搭档。由于相同结果只定义一次，旧图中不会另有一道 N(a,a) 门。多处同时化简也只会删除依赖或保留原依赖。对设计中的新表可以统一应用。若已发布表达式必须原样接受，禁止改写已冻结部分。v0.5 的深度上界证明已利用这一性质，本轮新增的是量化它对歧义的影响。

## 三　为什么 74 个唯一首选仍不够

对 88 张完整表的每一条派生定义，单独挖空一次。以原表为共同参照，重新计算所有可行父对，套用上述三条偏好。仅在最优候选只有一个时提议替换，并列时保留旧选择。先分别重放每个实际改动，再把同一张表的改动同时合并。此项压力测试允许修改定义，专门检验各个局部决定能否共存。

| 测试组 | 表数 | 单独重放通过的改动 | 合并后仍合法的表 | 搭档超额的表 |
|---|---:|---:|---:|---:|
| 二元 | 64 | 244 | 64 | 0 |
| 三元 | 24 | 1,231 | 0 | 24 |

在 D1n3-000 中，三元真值编号 239 原有一个搭档，十四条局部建议又各自选了它。合并后达到 15 个搭档，限额为 4。只看四项新增选择 N(151,239)、N(29,239)、N(57,239)、N(93,239)，加上那个保留的搭档就已经超额。每个单项都通过了重新求值、无环、深度、覆盖和配额检查。

这个反例否定了“对同一张表独立挑选每一点的最优改法就能安全合并”。它没有排除逐步扣除名额、预留必要搭档、联合求解或其他策略。三元样本来自同一套生成流程，24/24 不能外推为一般失败概率。

## 四　给 14 个目标分配剩余 3 个名额

真值编号 239 原有自配 N(239,239)→16。把它保留下来，固定其余未申请改动的定义，对十四项建议枚举从零到三项的全部组合。组合数依次为 1、14、91、364。470 种方案全部满足原约束。恰好选三项时，没有哪个申请者是必选的，也没有哪三个目标天然享有优先权。

再对恰选三项的 364 张表依次最小化下列指标。每一轮只保留此前所有指标均已达到最小值的表。

| 判据 | 最小值 | 并列方案数 |
|---|---:|---:|
| 整张表的最大深度 | 8 | 364 |
| 所有位置的深度之和 | 1,349 | 35 |
| 每个位置分别展开为表达式树后的门数之和 | 11,054 | 1 |

最后三个名额给了目标 146、156、210。获选规则为 N(125,239)→146、N(115,239)→156、N(61,239)→210。第二名第三项为 11,056。这里能作出唯一选择，既依赖特定的优化顺序，也依赖周围定义已经冻结。

**移除周围历史固定这一条件后，我找到六张同分表。** 对首选表的三个投影做六种置换，重算全部门和成本，得到六张不同的合法表，得分均为 (8,1349,11054)。只看循环置换，另两张各有 150 条按真值对齐的定义与第一张不同。三张表的恒真分别由 N(15,240)、N(51,204)、N(85,170) 生成，也就是分别选用了 x、y、z 及其取反。

换名后的表可以落在已冻结的 364 种方案之外。这里没有证明 11,054 是全空间最优值。更一般地，若整个候选空间和代价都对三循环不变，任意最优表至少有三个不同的同分代表。这由第一节的证明直接得到。若语言把这些代表视作同一等价类，仍需另证最优等价类是否唯一。

## 五　给主线的建议

下一次检验把输入分为两组。一组同时提供请求，另一组每次只发布一个请求且不可回退。以同一批尚未见过的表，比较按整组分配搭档和逐次分配的结果。先锁定规则、不得查作者表、并列就标明未决定，然后拿新表测试。分开报告完整建表率、仍有并列的目标数、最大搭档数、对旧定义的修改数和换名一致性。还原原作者单列成历史兼容指标。

值得保留的核心要求是非法组合在发布前就无法成立，发布后的每个能力有一个稳定定义。要把这件事做实，需要制度化处理几个候选争用同一个点的情况。至于能否从行为本身推导出唯一父对，应继续作为独立且可被反驳的强假设。


## 附录　独立复算

受验压缩包为 `Capability-Lab-v0.5.zip`，SHA-256 为 `04233d39affc80f7065ee3173e91915edf4b09685369c2122a8b0674b99a4d30`。将代码另存于解压目录旁的 `review05.py`，在原包根目录运行 `python -B ../review05.py`。使用标准库，在 Windows、Python 3.13.17 上复算。脚本只读原始数据，拒绝关闭断言的优化模式。完整运行末行应为 PASS。

```python
"""Run in the unmodified Capability-Lab-v0.5 directory. Python 3.11+, standard library."""
import sys, json
from itertools import combinations_with_replacement as pairs
from collections import Counter, defaultdict
from pathlib import Path
if not __debug__: raise RuntimeError("Run without -O")
def file(name):
    return json.loads(Path("data/blind/"+name+".json").read_bytes())
def basic(n):
    return ({12,10} if n==2 else {240,204,170}), (1<<(1<<n))-1
def normalize(a,b):
    h=a&b
    return (h,h) if h in (a,b) else (a,b)
def measures(n,rows):
    source,M=basic(n)
    depth=dict.fromkeys(source,0)
    size=dict.fromkeys(source,0)
    usage=Counter()
    if len(rows)!=M+1-len(source): return
    if {c for a,b,c in rows}!=set(range(M+1))-source: return
    for a,b,c in rows:
        if not (0<=a<=b<=M and M^(a&b)==c): return
        usage.update({a,b})
    if max(usage.values())>4: return
    rest=list(rows)
    for level in range(1,13):
        ready=[r for r in rest if r[0] in depth and r[1] in depth]
        if not ready: return
        for a,b,c in ready:
            depth[c]=level
            size[c]=size[a]+size[b]+1
            rest.remove([a,b,c])
        if not rest:
            return depth,size,max(depth.values()),sum(usage.values())
def roll(v,n):
    # A cyclic rotation of the variable positions.
    return sum(((v>>r)&1)<<((r>>1)|((r&1)<<(n-1))) for r in range(1<<n))
def rename(a,b,c,n):
    return (*sorted((roll(a,n),roll(b,n))),roll(c,n))
# Two-variable witness and the obstruction for 3-cycle invariance.
w=[[12,12,3],[10,10,5],[10,12,7],[7,7,8],[3,5,14],[14,14,1],
   [3,10,13],[5,12,11],[13,13,2],[11,11,4],[11,13,6],[6,6,9],[2,4,15],[15,15,0]]
assert set(map(tuple,w))=={rename(*row,2) for row in w}
print("n2 witness D",measures(2,w)[2],"k",max(Counter(v for a,b,c in w for v in {a,b}).values()))
# Witness submitted by Kimi. Order of parents normalized for checking.
kw=[[10,12,7],[12,12,3],[10,10,5],[3,5,14],[7,7,8],[5,12,11],[3,10,13],
    [14,14,1],[7,8,15],[11,13,6],[7,14,9],[15,15,0],[13,15,2],[11,15,4]]
assert set(map(tuple,kw))=={rename(*row,2) for row in kw}
assert measures(2,kw)[2]==4
assert max(Counter(v for a,b,c in kw for v in {a,b}).values())==3
def lift(v): return sum(3<<(2*r) for r in range(4) if v>>r&1)
def xz(v): return sum(((v>>r)&1)<<((r&2)|((r&4)>>2)|((r&1)<<2)) for r in range(8))
assert {lift(2),lift(4)}=={12,48} and {xz(12),xz(48)}=={68,34}
print("Kimi n2 witness OK, D=4 k=3. Swapping x,z changes the lifted (2,4) pair.")
for n in (2,3):
    s,M=basic(n)
    rot=[roll(v,n) for v in range(M+1)]
    fixed={x for x in range(M+1) if rot[x]==x}
    pairset=[(a,b) for a,b in pairs(range(M+1),2) if sorted([rot[a],rot[b]])==[a,b]]
    if n==3:
        assert not fixed&s and all(a in fixed and b in fixed for a,b in pairset)
    print("n, fixed truths, fixed pairs, fixed pairs with moving parents",n,len(fixed),len(pairset),
          sum(a not in fixed or b not in fixed for a,b in pairset))
totals={2:Counter(),3:Counter(),0:Counter()}
A=file('answer')['answers']['D1']
P=file('predictions')['D1']
for q in file("visible")["D1"]:
    n,c,key=q['n'],q['target'],q['id']
    s,M=basic(n)
    choices={}
    for a,b in pairs(range(M+1),2):
        if M^(a&b)!=c: continue
        info=measures(n,q["rest"]+[[a,b,c]])
        if info:
            depths,sizes,D,cost=info
            choices[a,b]=(depths[c],sizes[c])
    assert set(choices)==set(map(tuple,P[key]['proposal']['values']))
    keep={normalize(*ab) for ab in choices}
    assert keep and keep<=choices.keys()
    best=min(choices[ab][0] for ab in keep)
    by_depth={ab for ab in keep if choices[ab][0]==best}
    best_size=min(choices[ab][1] for ab in by_depth)
    by_size={ab for ab in by_depth if choices[ab][1]==best_size}
    orig=tuple(A[key]['rule'][:2])
    assert orig in choices
    rows=A[key]['rows']
    changed=[[*normalize(a,b),o] for a,b,o in rows]
    before,after=measures(n,rows),measures(n,changed)
    assert after and after[2]<=before[2] and after[3]<=before[3]
    if key=='D1n2-002': print(key,choices,keep,orig)
    for j in (n,0):
        count=totals[j]
        count.update(tests=1,changed_tables=int(rows!=changed))
        for name,pool in [('base',choices),('norm',keep),('depth',by_depth),('size',by_size)]:
            count[name+'_total']+=len(pool)
            count[name+'_unique']+=int(len(pool)==1)
            count[name+'_retained']+=int(orig in pool)
            count[name+'_exact']+=int(len(pool)==1 and orig in pool)
for n,v in totals.items(): print(n,dict(v))
# Retrospective stress test. Resolve each single hole independently against the
# same intact original table. Apply only unambiguous recommendations together.
pool={2:defaultdict(list),3:defaultdict(list)}
for n in (2,3):
    _,M=basic(n)
    for a,b in pairs(range(M+1),2):
        if normalize(a,b)==(a,b):
            pool[n][M^(a&b)].append((a,b))
num=Counter()
badcase=None
for q in file('visible')['D1']:
    key,n=q['id'],q['n']
    rows=A[key]['rows']
    depths,sizes,_,_=measures(n,rows)
    used=Counter(v for a,b,c in rows for v in {a,b})
    tail=Counter()
    desc={v:{v} for v in depths}
    for a,b,c in sorted(rows,key=lambda r:-depths[r[2]]):
        for v in {a,b}:
            desc[v]|=desc[c]
            tail[v]=max(tail[v],1+tail[c])
    together=[]
    for x,y,c in rows:
        avail={}
        for a,b in pool[n][c]:
            if a in desc[c] or b in desc[c]: continue
            if any(used[v]==4 for v in {a,b}-{x,y}): continue
            d=max(depths[a],depths[b])+1
            if d+tail[c]>12: continue
            avail[a,b]=(d,1+sizes[a]+sizes[b])
        if c==q['target']:
            assert set(avail)=={normalize(*pair) for pair in P[key]['proposal']['values']}
        score=min(avail.values())
        opt=[ab for ab,v in avail.items() if v==score]
        a,b=opt[0] if len(opt)==1 else (x,y)
        together.append([a,b,c])
    changed=sum(left!=right for left,right in zip(rows,together))
    for i,r in enumerate(together):
        if r!=rows[i]:
            assert measures(n,rows[:i]+[r]+rows[i+1:])
    costs=Counter(v for a,b,c in together for v in {a,b})
    for j in (n,0):
        num[j,'cases']+=1
        num[j,'swaps']+=changed
        num[j,'overflow']+=int(max(costs.values())>4)
        num[j,'ok']+=int(bool(measures(n,together)))
    if badcase is None and max(costs.values())>4:
        point=max(costs,key=costs.get)
        badcase=(key,point,used[point],costs[point],[(u,v) for u,v in zip(rows,together) if u!=v and point in v[:2]])
print("stress",dict(num))
print("example",badcase)

# All simultaneous selections of up to three of the 14 suggestions at point 239.
from itertools import combinations
key,point,start,proposed,changes=badcase
assert (key,point,start,proposed,len(changes))==('D1n3-000',239,1,15,14)
rows=A[key]['rows']
assert all(point not in u[:2] for u,v in changes)
print('original use',[r for r in rows if point in r[:2]])
for k in range(4):
    feasible=[]
    for batch in combinations(changes,k):
        plan={v[2]:v for u,v in batch}
        result=measures(3,[plan.get(r[2],r) for r in rows])
        if result:
            d,s,D,cost=result
            feasible.append(((D,sum(d.values()),sum(s.values())),tuple(sorted(plan))))
    best=min(score for score,comb in feasible)
    winners=[comb for score,comb in feasible if score==best]
    print('k',k,'feasible',len(feasible),'joint min (D, sum d, sum tree)',best,'ties',len(winners),'example',winners[0])

for prefix in [1,2,3]:
    print('3 suggestions / prefix criteria',prefix,'ties',sum(z[:prefix]==best[:prefix] for z,g in feasible))
print('first 3 choices',sorted(feasible)[:3])
print('winner rules',[v for u,v in changes if v[2] in winners[0]])
assert len(feasible)==364 and winners==[(146,156,210)]

picked={v[2]:v for u,v in changes if v[2] in winners[0]}
table=[picked.get(r[2],r) for r in rows]
orbit=[]
for _ in range(3):
    d,sz,D,cost=measures(3,table)
    assert (D,sum(d.values()),sum(sz.values()))==(8,1349,11054)
    orbit.append({c:(a,b) for a,b,c in table})
    table=[list(rename(*r,3)) for r in table]
assert len({frozenset(v.items()) for v in orbit})==3
print('equal-score rotations, different rules compared with first',
      [sum(v[c]!=orbit[0][c] for c in v) for v in orbit])
print('constant 255', [v[255] for v in orbit])
six=[]
for v in orbit:
    for swap in [False,True]:
        perm=xz if swap else (lambda x:x)
        rs=[[*sorted((perm(a),perm(b))),perm(c)] for c,(a,b) in v.items()]
        d,sz,D,_=measures(3,rs)
        assert (D,sum(d.values()),sum(sz.values()))==(8,1349,11054)
        six.append(frozenset(map(tuple,rs)))
print('all permutations: distinct',len(set(six)))
print('PASS')
```
