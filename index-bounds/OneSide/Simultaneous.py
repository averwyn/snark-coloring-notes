# SPDX-License-Identifier: MIT
"""Several changed terminals with jointly solved orientation and parity equations."""
from itertools import combinations
from MixedRank import edge,components

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


def solve(g,p,max_changes=None,*,fixed=None):
    """Return a checked (weighting, selected terminals) or None for an inconclusive search.

    At most one end of any matching edge may be selected. The two attachment
    edges at the mate of a changed vertex have opposite bits. The surviving
    role variable supplies both of their orders, even on a two-vertex label.
    """
    V=set(range(len(g)))
    assert V and len(p)==len(g) and set(p)<=set((0,1))
    assert all(len(g[v])==3 and v not in g[v] and
               all(w in V and v in g[w] for w in g[v]) for v in V)
    all_edges=sorted({edge(v,w) for v in V for w in g[v]})
    mate={}
    for v in V:
        same=[x for x in g[v] if p[x]==p[v]]
        assert len(same)<=1
        if same:mate[v]=same[0]
    D=set(mate)
    H=V-D
    assert all(len(g[v]&D)<=2 for v in D)
    terminals=sorted(v for v in D if len(g[v]&D)==1)
    labels=components(g,D)
    # Linear forms are stored as binary integers with constant term at bit 0.
    roles={}
    for i,L in enumerate(labels,1):
        start=min(L)
        roles[start]=1<<i
        order=[start]
        for u in order:
            for w in sorted(g[u]&D):
                required=roles[u]^int(mate[u]==w)
                if w not in roles:
                    roles[w]=required
                    order.append(w)
                assert roles[w]==required
    forms={}
    n=len(labels)
    for e in all_edges:
        v,w=e
        if v not in D:v,w=w,v
        if v not in D:
            n+=1
            forms[e]=1<<n
        else:
            forms[e]=p[v] if mate[v]==w else roles[v]
    def attempt(selected):
        T=set(selected)
        if any(mate[d] in T for d in T):return None
        F=forms.copy()
        for d in T:
            u=mate[d]
            for w in g[d]:F[edge(d,w)]=1-p[d]
            z=min(g[u]&H)
            F[edge(u,z)]^=1
        eq=[]
        for d in T:
            for a in g[d]&H:
                for x in g[a]-{d}:eq.append(F[edge(a,x)]^p[d])
        for v in H:
            a=p[v]
            for w in g[v]:a^=F[edge(v,w)]
            eq.append(a)
        rows={}
        for a in eq:
            while a>1:
                i=a.bit_length()-1
                if i not in rows:
                    rows[i]=a
                    break
                a^=rows[i]
            if a==1:return None
        x=1
        for i in sorted(rows):
            if (rows[i]&x).bit_count()%2:x|=1<<i
        assert all((a&x).bit_count()%2==0 for a in eq)
        weights={e:(b&x).bit_count()%2 for e,b in F.items()}
        total=[sum(weights[edge(v,w)] for w in g[v]) for v in range(len(g))]
        assert all(total[v]!=total[w] for v,w in all_edges)
        return weights,selected
    if fixed is not None:
        assert set(fixed)<=set(terminals) and len(fixed)==len(set(fixed))
        return attempt(tuple(sorted(fixed)))
    limit=len(terminals) if max_changes is None else min(max_changes,len(terminals))
    assert limit>=0
    for k in range(sum(p)%2,limit+1,2):
        for selected in combinations(terminals,k):
            result=attempt(selected)
            if result is not None:return result
    return None
