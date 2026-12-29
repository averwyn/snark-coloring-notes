# SPDX-License-Identifier: MIT
"""Enumerate canonical eight-label layouts at index four."""
from itertools import product
from functools import lru_cache
from collections import Counter
from pathlib import Path

n=8
I=range(n)
M=tuple((i,i+1) for i in range(0,n,2))
cross=tuple(product(range(4),range(4,8)))
group=[]
for a in product((False,True),repeat=7):
    group.append(tuple(i^(a[i//2])^(2*a[4+i//4])^(4*a[6]) for i in I))
assert len(set(group))==128

def perm(E,p):
    return tuple(sorted(tuple(sorted((p[i],p[j]))) for i,j in E))

def explicit():
    for m in range(1<<16):
        E=tuple(x for i,x in enumerate(cross) if m>>i&1)
        adj=[[] for i in I]
        for i,j in E:
            adj[i].append(j)
            adj[j].append(i)
        # A two-edge crossing path among defects whose endpoints
        # are not mates would improve the cut by reversing all three.
        if any(len(w)>1 for w in adj):
            continue
        stab=[]
        for p in group:
            q=perm(E,p)
            if q<E: break
            if q==E: stab.append(p)
        else:
            yield E,tuple(2-len(a) for a in adj),stab

words=[[] for i in I]
for v in product(range(3),repeat=n):
    k=sum(v)
    if k<2 or (2*sum(v[:4])-k)%3: continue
    if k==3 and max(v)>1: continue
    w=tuple(i for i in I for j in range(v[i]))
    words[w[0]].append((w,v))
for w in words:
    w.sort()

@lru_cache(None)
def splits(cap):
    i=next((i for i,x in enumerate(cap) if x),None)
    if i==None:
        return ((),)
    res=[]
    for w,v in words[i]:
        if len(w)>sum(cap):continue
        if not all(x<=y for x,y in zip(v,cap)):continue
        if 0<sum(cap)-sum(v)<2:continue
        for rest in splits(tuple(y-x for x,y in zip(v,cap))):
            if not rest or rest[0]>=w:
                res.append((w,)+rest)
    return tuple(res)

def cuts(E):
    for s in range(1,128): # complements
        d=lambda F:sum((s>>i^s>>j)&1 for i,j in F)
        m,q=d(M),d(E)
        if (r:=max(m,2-m)-q)>0:
            yield s,r

@lru_cache(None)
def contrib(w,s):
    a=sum(s>>i&1 for i in w)
    return min(a,len(w)-a)

def layouts():
    for E,cap,stab in explicit():
        cons=tuple(cuts(E))
        poss={(i^u,j^v) for i,j in E for u,v in [(0,0),(1,0),(0,1)]}
        for W in splits(cap):
            if any(len(w)==2 and w not in poss for w in W): continue
            if any(tuple(sorted(tuple(sorted(p[i] for i in w)) for w in W)) < W for p in stab[1:]):
                continue
            if any(sum(contrib(w,s) for w in W)<r for s,r in cons):continue
            yield E,W

if __name__=="__main__":
    count=Counter()
    with Path("four.txt").open("w",encoding="ascii") as out:
        for E,W in layouts():
            count[len(E)]+=1
            print("".join(str(i)+str(j) for i,j in E) or "-",
                  *("".join(map(str,w)) for w in W),file=out)
    print(count,sum(count.values()))
