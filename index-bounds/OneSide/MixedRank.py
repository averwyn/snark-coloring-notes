# SPDX-License-Identifier: MIT
"""Construct a weighting under the sufficient tests of MixedRank.md. Python 3.10+."""

if not __debug__:
    raise SystemExit("Assertions required.")


def edge(v,w):
    return (v,w) if v<w else (w,v)


def components(g,vertices):
    unseen=set(vertices)
    out=[]
    while unseen:
        r=min(unseen)
        unseen.remove(r)
        order=[r]
        for v in order:
            for w in sorted(g[v]):
                if w in unseen:
                    unseen.remove(w)
                    order.append(w)
        out.append(set(order))
    return out


def construct(g,p):
    """g is a list of neighbor sets, p is a list of side bits. Return weights and branch.

    None means the rank or usable-terminal test was inconclusive.
    Structural preconditions are checked by assertions.
    """
    V=set(range(len(g)))
    assert V and len(p)==len(g) and set(p)=={0,1}
    assert all(len(g[v])==3 and v not in g[v] and
               all(w in V and v in g[w] for w in g[v]) for v in V)
    assert len(components(g,V))==1
    mate={}
    for v in V:
        same=[w for w in g[v] if p[v]==p[w]]
        assert len(same)<=1
        if same:mate[v]=same[0]
    D=set(mate)
    H=V-D
    assert D and H and all(len(g[v]&D)<=2 for v in D)
    assert all(len(g[v]&H)>=2 for v in H)
    parts=components(g,H)
    labels=components(g,D)
    k=len(parts)
    idx={v:i for i,C in enumerate(parts) for v in C}
    contacts={v:sorted(g[v]&H) for v in D}
    def vector(v):
        a=0
        for x in contacts[v]:a^=1<<idx[x]
        return a
    def usable(v):
        if len(contacts[v])!=2:return False
        deleted=set(contacts[v])
        return all(len(components(g,C-deleted))==1 for C in parts)
    cols=[]
    for L in labels:
        z=0
        for v in L:z^=vector(v)
        assert z.bit_count()%2==0
        cols.append(z)
    def reduce(a,rows):
        coef=0
        while a and (j:=a.bit_length()-1) in rows:
            x,y=rows[j]
            a^=x
            coef^=y
        return a,coef
    def basis(columns):
        rows={}
        pivots=set()
        for i,c in columns:
            x,y=reduce(c,rows)
            if x:
                rows[x.bit_length()-1]=(x,y^(1<<i))
                pivots.add(i)
        return rows,pivots
    rows,B=basis(enumerate(cols))
    if len(B)!=k-1:return None
    chosen=None
    branch="ordinary"
    if sum(p)%2:
        for i,L in enumerate(labels):
            if i in B:continue
            v=next((v for v in sorted(L) if usable(v)),None)
            if v is not None:
                chosen=(i,v)
                branch="outside"
                break
        if chosen is None:
            for i in sorted(B):
                L=labels[i]
                if len(L)!=2 or not all(usable(v) for v in L):continue
                others,_=basis((j,cols[j]) for j in sorted(B-{i}))
                u,= [w for w in L if reduce(vector(w),others)[0]]
                chosen=(i,mate[u])
                branch="exchange"
                break
        if chosen is None:return None
    h={}
    for i,L in enumerate(labels):
        v=chosen[1] if chosen and i==chosen[0] else min(L)
        h[v]=1
        order=[v]
        for a in order:
            for b in sorted(g[a]&D):
                if b not in h:
                    h[b]=h[a]^1
                    order.append(b)
                assert h[a]!=h[b]
    weights={}
    for v in D:
        for w in g[v]:
            z=p[v] if mate[v]==w else p[v]^h[v]
            assert weights.setdefault(edge(v,w),z)==z
    pins=set()
    if chosen:
        i,v=chosen
        u=mate[v]
        weights[edge(u,v)]^=1
        weights[edge(u,contacts[u][0])]^=1
        pins=set(contacts[v])
        for a in pins:
            for w in g[a]&H:weights[edge(a,w)]=p[v]
        if branch=="exchange":cols[i]=vector(u)
    diff=0
    for w in H:
        parity=p[w]^sum(weights[edge(w,v)] for v in g[w]&D)
        diff^=(parity&1)<<idx[w]
    rows,_=basis((i,cols[i]) for i in sorted(B))
    rem,mask=reduce(diff,rows)
    assert not rem and len(rows)==k-1
    for i in B:
        if not (mask>>i)&1:continue
        if chosen and chosen[0]==i:
            assert branch=="exchange"
            u=mate[chosen[1]]
            for w in contacts[u]:weights[edge(u,w)]^=1
        else:
            for e in {edge(v,w) for v in labels[i] for w in g[v] if w!=mate[v]}:
                weights[e]^=1
    for C in parts:
        U=C-pins
        root=min(U)
        order=[root]
        parent={root:None}
        for v in order:
            for w in sorted(g[v]&U):
                weights.setdefault(edge(v,w),0)
                if w not in parent:
                    parent[w]=v
                    order.append(w)
        assert set(order)==U
        for v in reversed(order):
            error=(p[v]+sum(weights[edge(v,w)] for w in g[v]))%2
            if v==root:assert not error
            elif error:weights[edge(v,parent[v])]^=1
    assert set(weights)=={edge(v,w) for v in V for w in g[v]}
    assert set(weights.values())=={0,1}
    d=[sum(weights[edge(v,w)] for w in g[v]) for v in V]
    assert all(d[v]!=d[w] for v,w in weights)
    return weights,branch
