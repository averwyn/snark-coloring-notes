# SPDX-License-Identifier: MIT
from itertools import product
from pathlib import Path
import subprocess
def outcomes(edges,p):
    n=max(max(e) for e in edges)+1
    result=set()
    for bits in product(range(2),repeat=len(edges)):
        a=[0]*n
        for (u,v),c in zip(edges,bits):a[u]+=c;a[v]+=c
        for inputs in product(range(2),repeat=len(p)):
            d=a[:]
            for u,c in zip(p,inputs):d[u]+=c
            if all(d[u]!=d[v] for u,v in edges):result.add((inputs,tuple(d[u] for u in p)))
    return result
def works(rel,c,h):
    return any(tuple(c)==t and all(u!=v for u,v in zip(d,h)) for t,d in rel)
B=[(i,3+j) for i in range(3) for j in range(3) if i+j]
A=B+[(0,6),(6,7),(7,3)]
Q=[(i,4+j) for i in range(4) for j in range(3) if i!=j]
P=[(i,j) for i in range(3) for j in range(3,5)]
import sys
if not __debug__: raise RuntimeError('Keep assertions enabled')
exe=Path(sys.argv[1]).resolve()
data=subprocess.check_output([str(exe)],text=True).splitlines()
assert len(set(data))==len(data)==432
triples=[outcomes(P,[0,1,2]),outcomes(Q,[0,1,2])]
links=[outcomes(A,[6,7]),outcomes(B,[0,3])]
seen=set()
for line in data:
    s,code,r,l=map(int,line.split())
    assert s in (0,1) and 0<=code<216
    seen.add((s,code))
    v=[code//6**i%6 for i in range(3)]
    c=[x%2 for x in v];h=[x%2+x//2 for x in v]
    ok=works(triples[s],c,h)
    assert ok==(r>=0)
    mask=0
    for j in range(3):
        a=(j+1)%3;b=(j+2)%3
        possible=False
        for bit in [0,1]:
            d=c[a]+c[b]+bit
            if d not in (h[a],h[b]) and works(links[s],[c[j],bit],[h[j],d]):possible=True
        if not possible:mask|=1<<j
    assert mask==l and (r<0 or r==mask),(s,c,h,r,l,mask)
assert len(seen)==432
print("All 432 ordinary and 1296 shared-contact entries agree with exhaustive representative completions.")

