from itertools import combinations
from math import comb
A,B,C,E,H=map(set,[(5,9,17),(6,10,18),(17,18,20,24),(5,6,20),(9,10,24)])
D=A|B|C
L=[set(g) for i in range(9) for g in combinations(D,i) if not any(x<=set(g) for x in [A,B,C])]
print([sum(len(x)==i for x in L) for i in range(7)])
for n in (2,3):print(sum((-1)**len(g)*comb(sum(g<=x for x in L[1:]),n) for g in L))
def w(s):
 a,b,c,e,h=[int(s.isdisjoint(x)) for x in (A,B,C,E,H)]
 return 136+(1-c)*(2-a-b+a*b)*(68-2*e-2*h+e*h)
print(sum(map(w,L)))
