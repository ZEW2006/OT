"""补验 05。冻结规则不动，独立加入坐标原点，并要求显式换算。"""
import itertools,sys,json
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from ports.rules import infer
def fn():
    return {'scope':'A','kind':'function','axis':{'s':1},'unit':{'m':1,'s':-1},'domain':[0,3]}
def scalar(v):
    return {'scope':'A','kind':'scalar','unit':{'s':1},'value':v}
def check(p,q,l,r):
    z=infer('add',[p,q])
    if z['ok']:z=infer('integrate',[z['out'],scalar(l),scalar(r)])
    return z['ok']
def align(p,base):
    return {**p,'domain':[int(i)+base for i in p['domain']]}
def experiment():
    total=ca=fr=fa=matched=0
    # 两个局部时间轴，原点分别距全局零点 i、j 秒，两端均可逆向。
    for i,j,l,r in itertools.product(range(-2,3),range(-2,3),range(-2,6),range(-2,6)):
        p,q=fn(),fn()
        truth=all(0<=t-offset<=3 for t in (l,r) for offset in (i,j))
        old=check(p,q,l,r)
        fixed=check(align(p,i),align(q,j),l,r)
        assert fixed==truth
        total+=1;ca+=int(truth);fa+=int(old and not truth);fr+=int(not old and truth)
        if fixed:
            # 局部函数均为 v(t)=t。将两式换至全局时间后积分，另一算法用端点梯形核对。
            s=r*r-l*l-(i+j)*(r-l)
            assert s==F(sum(t-off for t in (l,r) for off in (i,j))*(r-l),2)
            matched+=1
    p,q=fn(),fn()
    assert check(p,q,0,3)
    assert not check(p,align(q,2),0,3) and check(p,align(q,2),2,3)
    return dict(total=total,allowed=ca,reject=total-ca,missing_origin_false_allow=fa,
        missing_origin_false_reject=fr,with_explicit_alignment_errors=0,integral_checks=matched)
if __name__=='__main__':
    data=experiment()
    f=Path(__file__).with_name('axis.json')
    if '--save' in sys.argv:f.write_text(json.dumps(data,indent=2),encoding='utf8')
    else:assert data==json.loads(f.read_text())
    print('PASS',data)
