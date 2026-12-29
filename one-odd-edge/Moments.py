"""Direct spin enumeration. Integer counts and rational moment comparisons."""
from itertools import product, combinations
from fractions import Fraction as Q
from math import prod
from OneEdge import path
from collections import Counter

def subsets(n):
    return [s for j in range(n+1) for s in combinations(range(n), j)]

def signed(parts, edges):
    n=len(parts)
    bad=[i for i,(u,v) in enumerate(edges) if parts[u]==parts[v]]
    slots=[[] for _ in parts]
    for i,(u,v) in enumerate(edges):
        slots[u].append((i,None))
        slots[v].append((i,bad.index(i) if i in bad else None))
    ports=[]
    for i,row in enumerate(slots):
        assert len(row)<=3
        while len(row)<3:
            row.append((len(edges)+len(ports), None))
            ports.append(i)
    m=len(ports)
    Sub=subsets(m)
    DS=subsets(len(bad))
    wt=[Q(1,3**parts.count(c)) for c in 'BA']
    result={}
    # Common factors 4^n and the uniform denominator are suppressed.
    for signs in product((-1,1), repeat=len(bad)):
        counts=[Counter(),Counter()]
        for bits in product((-1,1),repeat=len(edges)+m):
            o=None
            for row,c in zip(slots,parts):
                a,b,d=(bits[i]*(1 if j is None else signs[j]) for i,j in row)
                rev=int((a==b==d)!=(c=='A'))
                if o is None:o=rev
                elif o!=rev:break
            else:
                counts[o][bits[len(edges):]]+=1
        result[signs]=[[w*sum(k*prod(x[i] for i in S) for x,k in hist.items()) for S in Sub]
                       for w,hist in zip(wt,counts)]
    for t in DS:
        e=sum(1 if parts[edges[bad[i]][0]]=='A' else -1 for i in t)
        for j,S in enumerate(Sub):
            a=sum(1 if parts[ports[i]]=='A' else -1 for i in S)
            p,r=[sum(rows[o][j]*prod(s[i]for i in t) for s,rows in result.items())
                 for o in range(2)]
            if a%2:assert p==r==0
            else:assert r==p*Q(-1,3)**(a//2+e)
    if len(bad)==1 and parts[edges[bad[0]][0]]=='B':
        (p,r),(q,s)=result[(1,)],result[(-1,)]
        assert r[0]==2*q[0]-p[0]>=0 and s[0]==2*p[0]-q[0]>=0
        for j,S in enumerate(Sub):
            if len(S)!=2 or not all(parts[ports[i]]=='A' for i in S):continue
            if p[0] and abs(p[j])==p[0] and abs(q[j])==q[0]:
                if p[j]*q[j]<0:assert p[0]==q[0] and r[j]==p[j] and s[j]==q[j]
                else:assert 3*r[j]*p[0]==-p[j]*r[0] and 3*s[j]*q[0]==-q[j]*s[0]
    return len(DS)*len(Sub)

def legal():
    # Bipartite remainder with four distinguished contacts on its A vertices.
    # Extra unused slots are interleaved among them. Attach the new vertices
    # in each pairing, testing their common edge directly from the words.
    tests=0
    for n in (4,5,6,7):
        # Alternating path A B A ... A, each of the first four A's has
        # one named slot. Enumerate constant spins then nonconstant leaves.
        a=range(n)
        ports=[0]+list(a)+[n-1]
        F=(1,2,3,4)
        pr=[0,0]
        rr=[0,0]
        for spins in product((-1,1),repeat=n):
            weight=prod(1 if x==y else 2 for x,y in zip(spins,spins[1:]))
            z=[spins[ports[i]] for i in F]
            ok=[path((tuple(int(i>0) for i in pair[:2]),tuple(int(i>0) for i in pair[2:])),(None,None))
                    for pair in ((z[0],z[1],z[2],z[3]),(z[0],z[2],z[1],z[3]),(z[0],z[3],z[1],z[2]))]
            assert len(set(ok))==1
            if ok[0]:
                pr[0]+=weight
                pr[1]+=weight*spins[0]*spins[-1]
        for b in product((-1,1),repeat=n-1):
            # Enumerate the free spins at each reverse A node jointly.
            for z in product((-1,1),repeat=n+2):
                if any(x==y==t for x,y,t in zip((z[0],)+b,b+(z[-1],),z[1:-1])):continue
                score=1-9*prod(z[i]for i in F)
                rr[0]+=score
                rr[1]+=score*z[0]*z[-1]
        for k in (0,1):
            assert 6*pr[k]==(-3)**k*rr[k]
            tests+=1
    return tests

def local():
    for i,j,a in product(range(2),repeat=3):
        row=next((b,e,d)for b,e,d in product(range(2),repeat=3)
                 if path(((i,b),(e,),(a,),(j,d)),(None,)*4))
        print(''.join(map(str,(i,j,a))), '->',''.join(map(str,row)))
    for tag in 'PN':
        for i in range(2):
            s=1-i if tag=='P' else i
            assert path(((i,s),(s,),(i,),(1-i,1-i)),(tag,None,None,None))
    print('Four marked cases passed.')

if __name__=='__main__':
    total=0
    for n in range(3,8):
        edges=[(i,(i+1)%n)for i in range(n)]
        for colors in (('AB'*n)[:n],('BA'*n)[:n],('AABB'*n)[:n]):
            total+=signed(colors,edges)
    # Two repeated incidence pairs test the sign-dependent forced branch.
    total+=signed('ABBA',[(0,1),(0,1),(1,2),(2,3),(2,3)])
    print('Signed moment coefficients including the odd orders:',total)
    print('Legal-edge moment equalities:',legal())
    local()
