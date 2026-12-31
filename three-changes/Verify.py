# SPDX-License-Identifier: MIT
"""Audit displayed assignments, graph certificates and single-exception systems."""
from pathlib import Path
from itertools import product
from collections import Counter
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
    import re
    source=(here/'ThreeChanges.tex').read_text(encoding='utf8')
    data=re.findall(r'^([PS]\d) & \\wrd\{([01]+)\} & \\wrd\{([01]+)\} & \\wrd\{([0123]+)\}',source,re.M)
    assert [s for s,*_ in data]==['S1','S2','P1','P2','P3','P4','P5']
    edges=[(0,1),(2,3),(0,4),(2,4),(2,5),(1,5),(1,6),(3,6),(3,7),(0,7)]
    for name,t,b,s in data:
        C=name.startswith("S")
        stubs=[4,5,6,7] if C else [4,5,6,0,3]
        e=edges if C else edges[:-2]
        assert len(b)==len(e) and len(t)==len(stubs)
        h=[0]*(8 if C else 7);deg=h[:]
        for (i,j),val in zip(e,b):
            h[i]+=int(val);h[j]+=int(val);deg[i]+=1;deg[j]+=1
        for i,val in zip(stubs,t):
            h[i]+=int(val);deg[i]+=1
        assert set(deg)=={3} and h==list(map(int,s))
        assert all(h[i]!=h[j] for i,j in e)
        wrong={v for v,x in enumerate(h) if x%2!=(v>=4)}
        if C:
            assert wrong=={0,2,4}
            assert (t,h[4:]) in [('0111',[0,3,3,3]),('0010',[2,1,3,1])]
            assert (name=='S1')==(t=='0111')
        else:
            expected={'P1':{0},'P2':{3},'P3':{1,2,5},'P4':{1,2,5},'P5':set()}
            assert wrong==expected[name]
            assert t==dict(P1='00011',P2='00011',P3='00011',P4='10111',P5='10101')[name]
            assert h[4:]=={'P1':[1,1,1],'P2':[1,1,1],'P3':[1,2,1],
                          'P4':[3,0,3],'P5':[1,1,3]}[name]
    internal=edges+[(8,4),(8,5),(9,6),(9,7)]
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
    print('read and verified all 7 local assignments from the manuscript')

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

def audit_graph(t):
    s,e=auxiliary(t)
    assert len(s)==16+6*t and sum(s)==11+4*t
    a=adjacency(len(s),e)
    assert all(any(s[j]==1 for j in a[i]) for i in range(len(s)) if s[i])
    assert all(s[u] or s[v] for u,v in e)
    V=set(range(len(s)))
    assert all(reach(a,V,{u,v})==V for u,v in e)
    if t<=2:assert not tait(a,e)
    p,w,pieces=make(t)
    n=len(p)
    assert n==106+36*t and len(pieces)==9+3*t
    A=adjacency(n,w);V=set(range(n))
    assert all(not(A[i]&A[j]) for i,j in w)
    assert all(reach(A,V,{u,v})==V for u,v in w)
    M=[(i,j) for i,j in w if p[i]==p[j]]
    D={i for edge in M for i in edge}
    assert len(M)==18+6*t and len(D)==2*len(M)
    assert not any(p[i] for i in D) and all(len(A[i]&D)==1 for i in D)
    H=V-D
    assert reach(A,H)==H and sum(len(A[i]&H) for i in H)==2*(len(H)-1)
    assert sum(p)%2==1
    for j,(start,_,_) in enumerate(pieces):
        q,h,c=make(t,j)
        assert p==q and h.keys()==w.keys() and c==pieces
        target={start,start+2,start+4}
        direct(p,h,target)
        direct([x^1 for x in p],{e:1-b for e,b in h.items()},target)
        if not j:
            yes=[x^int(i in target) for i,x in enumerate(p)]
            assert feasible(A,list(w),yes)
    for i in range(n):
        p[i]^=1
        assert not feasible(A,list(w),p),(t,i)
        p[i]^=1
    print(f't={t} order={n} index={len(M)} tree={len(H)} single exceptions excluded={n} triples verified={2*len(pieces)}')
    return n,2*len(pieces)

def alltests():
    local()
    assert (here/'Example106.txt').read_text(encoding='ascii')==serialize(0)
    totals=[audit_graph(t) for t in [0,1,2,4,9]]
    print('total single targets rejected',sum(n for n,_ in totals))
    print('total three-exception weightings checked',sum(a for _,a in totals))
    print('auxiliary edge-coloring checks passed for t=0,1,2')
    print('all checks passed')

if __name__=='__main__':alltests()
