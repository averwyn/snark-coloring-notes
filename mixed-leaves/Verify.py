# SPDX-License-Identifier: MIT
"""Audit displayed assignments, graph certificates and single-exception systems."""
from pathlib import Path
from itertools import product
from collections import Counter
import re
from Family import make,auxiliary,serialize

here=Path(__file__).resolve().parent
if not __debug__:raise SystemExit("Run without -O")

def adjacency(n,edges):
    A=[set() for _ in range(n)]
    for a,b in edges:
        assert 0<=a<b<n and b not in A[a]
        A[a].add(b);A[b].add(a)
    assert all(len(s)==3 for s in A)
    return A

def reach(A,allowed,omit=()):
    todo=[next(iter(allowed))];used=set(todo)
    for u in todo:
        for v in A[u]:
            if v in allowed and v not in used and {u,v}!=omit:
                todo.append(v);used.add(v)
    return used

def direct(p,w,target):
    d=[0]*len(p)
    for (a,b),x in w.items():
        assert x in (0,1)
        d[a]+=x;d[b]+=x
    assert all(d[a]!=d[b] for a,b in w)
    assert {i for i,s in enumerate(p) if d[i]%2!=s}==target
    return d

def local():
    square=[(0,1),(2,3),(0,4),(2,4),(2,5),(1,5),(1,6),(3,6),(3,7),(0,7)]
    internal=square+[(8,4),(8,5),(9,6),(9,7)]
    text=(here/'MixedLeaves.tex').read_text(encoding='utf8')
    bits=re.findall(r'^(Ordinary|Special)\s*& \\wrd\{([01]{10})\} & \\wrd\{([01]{4})\} & \\wrd\{([01]{2})\}',text,re.M)
    assert [r[0] for r in bits]==['Ordinary','Special']
    for name,a,b,c in bits:
        for swap in [0,1]:
            p=[v^swap for v in [0,0,0,0,1,1,1,1,0,0]]
            d=[0]*10
            for (u,v),bit in zip(internal,a+b):
                d[u]+=int(bit)^swap
                d[v]+=int(bit)^swap
            d[8]+=int(c[0])^swap
            d[9]+=int(c[1])^swap
            assert all(d[u]!=d[v] for u,v in internal)
            changed={i for i in range(10) if d[i]%2!=p[i]}
            assert changed==({0,2,4} if name=='Special' else set())
            assert (c[0]!=c[1])==(name=='Special')
    print('checked both displayed weights in both orientations')
    # In Section 4 the order at the mate can be reversed freely.
    for take in product([0,1],repeat=2):
        for z,order in product([0,1],repeat=2):
            single=take[0]*order+take[1]*(1-order)
            simultaneous=z+sum(take)
            if sum(take)%2==0:
                assert (single+simultaneous)%2==(z^(sum(take)==2))
            else:
                assert single!=take[0]*(1-order)+take[1]*order
    print('checked the two far-shore contributions and the free order')
    for last in (0,1):
        counts=Counter()
        for v in product((0,1),repeat=8):
            s=v+(0,last)
            r=sum(s[i]==s[j] for i,j in internal)
            assert r>=2
            counts[r]+=1
            if not last and r==2:assert v==(0,0,0,0,1,1,1,1)
        assert sum(counts.values())==256
        print('two attachment sides 0',last,'cut costs',sorted(counts.items()))
    # For x and y in the leaf argument the only common-parity
    # forbidden sum is one. Enumerate the possible boundary bits.
    for x,y in product([0,1],repeat=2):
        # incoming one at a degree-two contact, or two boundary ones at a leaf
        for t in [1,2]:
            d=t+x+(y if t==1 else 0)
            if d%2==0: continue
            if t==2:assert d==3
            if t==1:assert (d==3)==(x==1 and y==1)
    print('checked 512 cut assignments and the leaf comparison')

def feasible(A,E,p):
    # Work over F2 with the constant in column zero and variables 1,...,m.
    # Same-parity endpoints must have their common bit equal to that parity.
    # Their other two bits at each end must agree, oppositely across the edge.
    n=len(A)
    z=[{} for _ in range(n)]
    for k,(u,v) in enumerate(E,1):
        z[u][v]=z[v][u]=1<<k
    rows=[]
    for i in range(n):
        a,b,c=z[i].values()
        rows.append(a^b^c^p[i])
    for i,j in E:
        if p[i]!=p[j]:continue
        rows.append(z[i][j]^p[i])
        a,b=[v for x,v in z[i].items() if x!=j]
        c,d=[v for x,v in z[j].items() if x!=i]
        rows.extend((a^b,c^d,a^c^1))
    piv={}
    for x in rows:
        while x>1:
            a=x.bit_length()-1
            if a not in piv:
                piv[a]=x;break
            x^=piv[a]
        if x==1:return False
    return True

def tait(A,E):
    # A small independent check on the auxiliary graphs.
    used=[0]*len(A)
    def extend(edges):
        if not edges:return True
        i,j=max(edges,key=lambda t:(used[t[0]]|used[t[1]]).bit_count())
        options=7^(used[i]|used[j])
        if not options:return False
        rest=edges-{(i,j)}
        for t in (1,2,4):
            if not options&t:continue
            used[i]|=t;used[j]|=t
            if extend(rest):return True
            used[i]^=t;used[j]^=t
        return False
    return extend(set(E))

def audit_graph(k,l):
    s,e=auxiliary(k,l)
    assert len(s)==10+6*(k+l) and sum(s)==5+4*k+2*l
    a=adjacency(len(s),e)
    touched={i for i in range(len(s)) if any(s[i]==s[j] for j in a[i])}
    assert all(i in touched or a[i]&touched for i in range(len(s)))
    V=set(range(len(s)))
    assert all(reach(a,V,{u,v})==V for u,v in e)
    if k+l<=1:assert not tait(a,e)
    p,w,pieces=make(k,l)
    n=len(p)
    assert n==70+36*(k+l) and len(pieces)==6+3*(k+l)
    A=adjacency(n,w);V=set(range(n))
    assert all(not(A[i]&A[j]) for i,j in w)
    assert all(reach(A,V,{u,v})==V for u,v in w)
    M=[(i,j) for i,j in w if p[i]==p[j]]
    D={i for edge in M for i in edge}
    assert Counter(p[a] for a,b in M)=={0:6+6*k,1:6+6*l}
    assert len(D)==2*len(M) and all(len(A[i]&D)==1 for i in D)
    H=V-D
    assert reach(A,H)==H and sum(len(A[i]&H) for i in H)==2*(len(H)-1)
    assert {len(A[i]&H) for i in H}=={1,3}
    assert sum(p)%2==1
    for j,(start,_,_) in enumerate(pieces):
        q,h,c=make(k,l,j)
        assert p==q and h.keys()==w.keys() and c==pieces
        target={start,start+2,start+4}
        direct(p,h,target)
        direct([x^1 for x in p],{e:1-b for e,b in h.items()},target)
        if not j:
            yes=[x^int(i in target) for i,x in enumerate(p)]
            assert feasible(A,list(w),yes)
    for i in range(n):
        p[i]^=1
        assert not feasible(A,list(w),p),(k,l,i)
        p[i]^=1
    print(f'k={k} l={l} order={n} index={len(M)} tree={len(H)} single exceptions excluded={n} triples verified={2*len(pieces)}')
    return n,2*len(pieces)

def alltests():
    local()
    assert (here/'Example70.txt').read_text(encoding='ascii')==serialize(0,0)
    trials=[(0,0),(1,0),(0,1),(1,1),(3,2),(0,5),(4,5)]
    vals=[audit_graph(*t) for t in trials]
    print('totals',sum(q[0] for q in vals),'single positions;',sum(q[1] for q in vals),'triples')
    print('PASS')

if __name__=='__main__':alltests()
