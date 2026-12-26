"""Construct a feasible set from the cut criteria of Section 4.

The linear test can also succeed outside those criteria. None is inconclusive.
Edge keys are ordered pairs of integers (smaller endpoint first).
"""
from independent import edge, require, extend


def construct(adj,p):
    """For a cut p whose uncut edges are a matching, try the parity construction.

    Tries no change, or a single saturated center with both contacts outside D.
    The cut need not be maximum. The function checks any returned certificate.
    """
    adj=[set(a) for a in adj]
    n=len(adj)
    require(len(p)==n and set(p)<={0,1})
    require(all(len(a)==3 and v not in a and all(0<=w<n and v in adj[w] for w in a)
                for v,a in enumerate(adj)))
    edges=sorted((v,w) for v,a in enumerate(adj) for w in a if v<w)
    index={e:1<<i for i,e in enumerate(edges)}
    M=[(v,w) for v,w in edges if p[v]==p[w]]
    mate={v:w for e in M for v,w in (e,e[::-1])}
    require(len(mate)==2*len(M))
    D=set(mate)
    def var(v,w):return index[edge(v,w)]
    def eqns(u):
        for v in range(n):
            yield sum(var(v,w) for w in adj[v]), p[v]^int(v==u)
        for v,w in M:
            if u in (v,w):
                continue
            a,b=sorted(adj[v]-{w})
            c,d=sorted(adj[w]-{v})
            yield var(v,w),p[v]
            yield var(v,a)^var(v,b),0
            yield var(w,c)^var(w,d),0
            yield var(v,a)^var(w,c),1
        if u is not None:
            w=mate[u]
            for v in adj[u]:
                yield var(v,u),1-p[u]
                if v!=w:
                    for a in adj[v]-{u}:
                        yield var(v,a),p[u]
            a,b=sorted(adj[w]-{u})
            yield var(w,a)^var(w,b),1
    pivots=([None] if sum(p)%2==0 else
            [u for u in sorted(D) if not ((adj[u]-{mate[u]})&D)])
    for u in pivots:
        t=extend({},eqns(u))
        if t is None:continue
        val=0
        for i in sorted(t):
            mask,rhs=t[i]
            val|=(rhs^((mask&val).bit_count()%2))<<i
        bits={e:int(bool(index[e]&val)) for e in edges}
        d=[sum(bits[edge(v,w)] for w in adj[v]) for v in range(n)]
        require(all(d[x]!=d[y] for x,y in edges))
        require(all(d[x]%2==(p[x]^int(x==u)) for x in range(n)))
        return {v for v in range(n) if d[v] in (0,3)},bits,u
    return None
