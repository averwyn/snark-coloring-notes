# SPDX-License-Identifier: MIT
"""Small examples testing boundary hypotheses and the two uniform core lists."""
from itertools import product, combinations
from collections import defaultdict
from Verify import C,cores,forms,num,words,perms

if not __debug__:
    raise RuntimeError("Run without -O")

def evaluate(U,k):
    assert len(U)==k
    E=[(i,k+j) for i,u in enumerate(U) for j in range(k) if u>>(k-1-j)&1]
    assert len(E)==3*k-2
    ports=(0,1,k,k+1)
    vertices=set(range(2*k))
    adj=[set() for _ in vertices]
    for u,v in E:
        adj[u].add(v);adj[v].add(u)
    assert all(len(adj[v])+(v in ports)==3 for v in vertices)
    def connected(V):
        seen={min(V)}
        todo=list(seen)
        for i in todo:
            for j in adj[i]:
                if j in V and j not in seen:
                    todo.append(j);seen.add(j)
        return seen==V
    assert connected(vertices)
    for x,z in ((0,1),(1,0),(k,k+1),(k+1,k)):
        assert not (adj[x]&set(ports)) and adj[x]!=adj[z]
        assert connected(vertices-{x,z}-adj[x])
    ids=[(1<<i)|(1<<j) for i,j in E]
    for s in range(1,1<<(2*k)):
        if s.bit_count()<2:continue
        assert 3*s.bit_count()-2*sum((e&s)==e for e in ids)>=4
    # Group all weights by the sums on the four contacts before inputs.
    groups=defaultdict(set)
    internal=[(a,b) for a,b in E if a not in ports and b not in ports]
    boundary=[(a,b) for a,b in E if a in ports or b in ports]
    for w in range(1<<len(E)):
        d=[0]*(2*k)
        for i,(a,b) in enumerate(E):
            if w>>i&1:d[a]+=1;d[b]+=1
        if any(d[i]==d[j] for i,j in internal):continue
        for b in product(range(2),repeat=4):
            h=d.copy()
            for i,t in enumerate(ports):h[t]+=b[i]
            if any(h[i]==h[j] for i,j in boundary):continue
            groups[b].add(tuple(h[i] for i in ports))
    ans=0
    for q in words:
        b=tuple(x//3 for x in q)
        forbidden=[x//3+x%3 for x in q]
        if any(all(a!=b for a,b in zip(degrees,forbidden)) for degrees in groups[b]):
            ans|=1<<num(q)
    return ans

def pair():
    out=0
    for q in words:
        t=[x//3 for x in q]
        d=[x//3+x%3 for x in q]
        for w in (0,1):
            a=t[0]+t[1]+w
            b=t[2]+t[3]+w
            if a!=b and a not in d[:2] and b not in d[2:]:out|=1<<num(q)
    assert out.bit_count()==310
    return out

def examples():
    e,o=cores()
    odd=evaluate((6,5,28,19,11),5)
    even=evaluate((12,3,42,37,25,22),6)
    assert not(o&~odd or e&~even)
    def orbit(s):
        q=tuple(map(int,s))
        return set(perms(q)) | set(perms(tuple(5-x for x in q)))
    lost1=set(q for q in words if (pair_mask>>num(q)&1) and not (odd>>num(q)&1))
    lost2=set(q for q in words if (C>>num(q)&1) and not (even>>num(q)&1))
    assert lost1==orbit('0044')|orbit('0244')|orbit('1133')
    assert lost2==orbit('0314')
    print('order 10',odd.bit_count(),'feasible, requests lost from a single edge',len(lost1))
    print('order 12',even.bit_count(),'feasible, requests lost from a four-cycle',len(lost2))
    print('core examples passed')

pair_mask=pair()
if __name__=='__main__':examples()

