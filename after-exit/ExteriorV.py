# SPDX-License-Identifier: MIT
"""Audit for ExteriorV.md. Usage: python -B ExteriorV.py 11 with CheckR.py available."""
import sys
from pathlib import Path
from itertools import product,permutations,combinations,combinations_with_replacement
from CheckR import STATES, MARKS, ALL, FAR, IS_M, solve, mask

def valid(adj,B,v,S):
    n = len(adj)
    ends = {0,v,*S}
    def get(w,x=-1,y=-1):
        q = [w]
        vis = {w}
        for a in q:
            for b in adj[a]:
                if (a,b) not in ((x,y),(y,x)) and b not in vis:
                    vis.add(b)
                    q.append(b)
        return vis
    if len(get(0))<n:
        return False
    for i in B:
        for j in adj[i]:
            if not (get(i,i,j)&ends) or not (get(j,i,j)&ends):
                return False
    rows = [b for b in B if b!=v and len(adj[b])+int(b in S)==3]
    for k in range(1,len(rows)+1):
        for z in combinations(rows,k):
            if len(set().union(*(adj[b] for b in z))) <= k:
                return False
    return True

def graphs(n,extra):
    for k in range(2,n-extra):
        if 2*k-1>3*(n-k)-extra-1 or 3*k-1<2*(n-k)-extra-1:
            continue
        B = range(k,n)
        S = list(range(k+1,k+1+extra))
        A = range(k)
        choices = sorted(list(combinations(A,1))+list(combinations(A,2)))
        other = sorted(list(combinations(A,2))+list(combinations(A,3)))
        for d in (1,):
            if d>=k:
                continue
            t = tuple(range(1,d+1))
            stabilizer = [(0,)+p for p in permutations(range(1,k)) if sorted(p[:d])==list(t)]
            for st in combinations_with_replacement(choices,extra):
                def pmap(row,p):
                    return tuple(sorted(tuple(sorted(p[x] for x in r)) for r in row))
                if any(pmap(st,p)<st for p in stabilizer):
                    continue
                base = (t,)+st
                pp = [p for p in stabilizer if pmap(st,p)==st]
                for tail in combinations_with_replacement(other,n-k-1-extra):
                    mat=base+tail
                    if not all(2<=sum(a in r for r in mat)+(a==0)<=3 for a in A):
                        continue
                    if any(pmap(tail,p)<tail for p in pp):
                        continue
                    adj=[[] for i in range(n)]
                    for b,r in enumerate(mat,k):
                        for a in r:
                            adj[a].append(b)
                            adj[b].append(a)
                    if valid(adj,B,k,S):
                        yield adj,k,S

def main(N):
    for n in range(4,N+1):
        total=count=bad=0
        for extra in (1,):
            for adj,v,S in graphs(n,extra):
                total+=1
                marked=[i for i,Nb in enumerate(adj) if i!=v and len(Nb)+int(i in {0,v,*S})==2]
                for ec in (0,1):
                    for labels in product('PN',repeat=len(marked)):
                        count+=1
                        dom=[ALL]*n
                        for i,c in zip(marked,labels):
                            dom[i]=MARKS[c][len(adj[i])]
                        dom[S[0]] &= FAR[0]
                        dom[v] &= mask(lambda w: STATES[w[1]][0]==ec)
                        good=False
                        for t in (0,1):
                            d=dom.copy()
                            d[0]&=FAR[t]
                            d[v]&=FAR[t]
                            if solve(adj,d,range(n)):
                                good=True
                                break
                        if not good:
                            raise AssertionError((v,S,adj,dict(zip(marked,labels)),ec))
        print(n,total,count,bad,flush=True)

if __name__=='__main__':
    main(int(sys.argv[1]))
