"""Two-terminal blocks for the short-path problem. Only the Python standard library is used."""
from itertools import combinations, product
from collections import Counter
from pathlib import Path

CODES = dict(A='OSP@@?QCOQ@?@H@A?O_?b',B='OqG___GA?H?a?g?a?IOAI',P='ISP@PGXD_',C='MSP@@?QCOS@C@Q@D?',W='KSP@P?UCOQ?b')

def require(ok):
    if not ok:
        raise AssertionError("check failed")

def graph6(s):
    n=ord(s[0])-63
    pairs=[(u,v) for v in range(n) for u in range(v)]
    require(len(s)==1+(len(pairs)+5)//6)
    return n,sorted(e for i,e in enumerate(pairs) if
                    (ord(s[1+i//6])-63)&(32>>(i%6)))

def norm(e):
    return sorted(tuple(sorted(x)) for x in e)

def adjacency(n,edges):
    a=[set() for _ in range(n)]
    for u,v in edges:
        require(0<=u<v<n and v not in a[u])
        a[u].add(v)
        a[v].add(u)
    return a

def parts(a,X):
    rem=set(X)
    while rem:
        seen={min(rem)};queue=list(seen)
        for x in queue:
            for v in (a[x]&rem)-seen:
                seen.add(v)
                queue.append(v)
        rem-=seen
        yield seen

def joint(a):
    return len(next(parts(a,range(len(a)))))==len(a)

def girth(a):
    g=len(a)+1
    for r in range(len(a)):
        ds={r:0};pr={r:-1};q=[r]
        for x in q:
            for y in a[x]:
                if y not in ds:
                    ds[y]=ds[x]+1;pr[y]=x;q.append(y)
                elif pr[x]!=y:
                    g=min(g,ds[y]+ds[x]+1)
    return g

def verify_graph(n,edges,block=False):
    a=adjacency(n,edges)
    require(joint(a) and all(len(a[x])==3-(block and x<2) for x in range(n)))
    for x,y in edges:
        a[x].remove(y);a[y].remove(x)
        require(joint(a))
        a[x].add(y);a[y].add(x)
    return girth(a)

def labels(n,edges,internal,left=None,right=None,bound=4):
    # All interior edges have assigned bits. If the two dangling bits are
    # specified, the sums include them but comparisons use only interior edges.
    require(len(internal)==len(edges) and not set(internal)-{0,1})
    d=[0]*n
    if left is not None: d[0],d[1]=left,right
    for (u,v),c in zip(edges,internal):
        d[u]+=c;d[v]+=c
    if any(d[u]==d[v] for u,v in edges):return
    h=[set() for x in d];mixed={x for x,z in enumerate(d) if z in (1,2)}
    for u,v in edges:
        if u in mixed and v in mixed:
            h[u].add(v);h[v].add(u)
    if any(len(ne)>2 for ne in h):return
    comps=list(parts(h,mixed))
    if any(len(C)>bound or sum(len(h[v]) for v in C)!=2*(len(C)-1) for C in comps):return
    if left is None:return d,comps
    sig=[]
    for x,c in enumerate((left,right)):
        order=next((len(C) for C in comps if x in C),0)
        sig.append((c,d[x],bound if len(h[x])==2 else order))
    return tuple(sig),any({0,1}<=C for C in comps)

def profiles(t,bound=4):
    n,edges=graph6(CODES[t]) if isinstance(t,str) else t
    a=adjacency(n,edges)
    # Each assignment to the three incidences of the next vertex is tried
    # exactly once, unless it disagrees with an earlier edge or has an
    # equal sum on an edge whose two endpoints have already been set.
    order=[]
    while len(order)<n:
        w=max(set(range(n))-set(order),key=lambda x:(len(a[x]&set(order)),-x))
        order.append(w)
    d={};bits={}
    data=Counter()
    def possible(x):
        if d[x] in (0,3):return True
        seen={x}
        q=[x]
        ne=0
        for u in q:
            h=[v for v in a[u] if d.get(v) in (1,2)]
            if len(h)>2:return False
            ne+=len(h)
            for v in h:
                if v not in seen:
                    seen.add(v)
                    if len(seen)>bound:return False
                    q.append(v)
        return ne==2*len(q)-2
    def go(k):
        if k==n:
            r=labels(n,edges,[bits[e] for e in edges],0,bits[-1,1],bound)
            if r:data[r]+=1
            return
        x=order[k]
        nbr=sorted(a[x]|({-1} if x<2 else set()))
        old={d[y] for y in a[x] if y in d}
        for w in product((0,1),repeat=3):
            if sum(w) in old or x==0 and w[0]:continue
            if any(y in d and bits[min(x,y),max(x,y)]!=c for y,c in zip(nbr,w)):continue
            d[x]=sum(w)
            for y,c in zip(nbr,w):bits[min(x,y),max(x,y)]=c
            if possible(x):go(k+1)
            del d[x]
    go(0)
    return data

def show(sig):
    (x,y),tied=sig
    return ''.join(map(str,x))+('-' if tied else '/')+''.join(map(str,y))

if __name__=='__main__':
    for t in CODES:
        n,e=graph6(CODES[t])
        a=adjacency(n,e)
        g=verify_graph(n,e,True)
        w=profiles(t)
        print(t,n,len(e),'girth',g,'words',sum(w.values()),'types',len(w))
        print(e)
        print(' '.join(show(s)+'('+str(w[s])+')' for s in sorted(w)))
