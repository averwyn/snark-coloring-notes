# SPDX-License-Identifier: MIT
"""Exhaust the small abstract column patterns in the full rank argument."""
from itertools import combinations, combinations_with_replacement

def basis(columns):
    b={}
    for m in columns:
        while m:
            i=m.bit_length()-1
            if i not in b:
                b[i]=m
                break
            m^=b[i]
    return len(b)

def check(h,n):
    pairs=[0]+[(1<<i)|(1<<j) for i,j in combinations(range(h),2)]
    labels=list(combinations_with_replacement(pairs,2))
    sides=[{v for v in pairs if (v&k).bit_count()==1} for k in range(1,1<<(h-1))]
    seen=ranked=passing=0
    for L in combinations_with_replacement(labels,n):
        seen+=1
        M=[u^v for u,v in L]
        if basis(M)!=h-1:
            continue
        ranked+=1
        if any(sum(u in f for e in L for u in e)<2 for f in sides):
            continue
        passing+=1
        assert any(u and basis(M[:j]+[v]+M[j+1:])==h-1
                   for j,(a,b) in enumerate(L) for u,v in [(a,b),(b,a)])
    assert passing
    print("h",h,"labels",n,"abstract multisets",seen,"full rank",ranked,"passing switch condition",passing)

if __name__=="__main__":
    for h,n in [(2,4),(3,4),(4,4),(5,4)]:
        check(h,n)
