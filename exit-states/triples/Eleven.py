"""Check the eleven-vertex full guard directly, including non-Tait status."""
from itertools import product
E=[(0,3),(0,4),(1,2),(1,5),(2,6),(3,7),(3,8),(4,9),(4,10),
   (5,7),(5,9),(6,8),(6,10),(7,10),(8,9)]
A=[set()for _ in range(11)]
for u,v in E:A[u].add(v);A[v].add(u)
assert all(len(a)==3-(i<3)for i,a in enumerate(A))
for i,j in E:
    assert not A[i]&A[j]
    V=[0]
    for v in V:
        for w in A[v]:
            if w not in V and {v,w}!={i,j}:V.append(w)
    assert len(V)==11
def check(t,s):
    d=list(t)+[0]*8
    for x,(i,j) in zip(s,E,strict=True):
        d[i]+=x;d[j]+=x
    assert all(d[x]!=d[y]for x,y in E)
    mix={v for v,x in enumerate(d)if x in (1,2)}
    assert {0,1,2}<=mix and all(len(A[v]&mix)<=1 for v in mix)
words=['111011111001100','010110011111100','010110011111100','110011111001100']
for p in product((0,1),repeat=3):
    s=words[(2*p[1]+p[2])^(3*p[0])]
    check(p,[int(i)^p[0] for i in s])
def search(edges,masks):
    if not edges:return True
    a,b=min(edges,key=lambda x:(masks[x[0]]&masks[x[1]]).bit_count())
    for c in (1,2,4):
        if masks[a]&masks[b]&c:
            masks[a]^=c;masks[b]^=c
            if search(edges-{(a,b)},masks):return True
            masks[a]^=c;masks[b]^=c
    return False
assert not search(set(E)|{(0,11),(1,12),(2,13)},[7]*14)
print('11-vertex guard: eight saturated patterns, mixed components of order at most two, non-Tait.')
