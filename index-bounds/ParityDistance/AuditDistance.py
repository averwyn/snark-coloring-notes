# SPDX-License-Identifier: MIT
"""Exact elimination on the witness graph. No construction code or block data."""
from itertools import combinations, permutations, product
from pathlib import Path
from collections import Counter

if not __debug__:
    raise SystemExit("Assertions required.")

def order(g):
    H={i:set(N) for i,N in enumerate(g)}
    result=[]
    width=0
    while H:
        v=min(H,key=lambda i:(sum(a not in H[b] for a,b in combinations(H[i],2)),len(H[i]),i))
        S=H.pop(v)
        width=max(width,len(S))
        for w in S:H[w]=(H[w]|S)-{v,w}
        result.append(v)
    return result,width


def eliminate(g,E,seq,mode,p=None):
    # Factors are tables of costs for assignments to their live vertices.
    # A missing entry is infeasible. Unconstrained vertex states have cost zero.
    if mode=="cut":domain=range(2)
    elif mode=="tait":domain=list(permutations(range(3)))
    else:domain=list(product(range(2),repeat=3))
    factors=[]
    for u,v in E:
        i=g[u].index(v)
        j=g[v].index(u)
        if mode=="cut":
            pairs={(a,b):int(a==b) for a in domain for b in domain}
        else:
            pairs={(a,b):0 for a in domain for b in domain if a[i]==b[j] and
                   (mode=="tait" or sum(a)!=sum(b))}
        factors.append(((u,v),pairs))
    trace=[]
    for v in seq:
        live=[F for F in factors if v in F[0]]
        factors=[F for F in factors if v not in F[0]]
        other=tuple(sorted(set().union(*(set(U) for U,D in live))-{v}))
        pos={x:i for i,x in enumerate(other)}
        update={}
        preds={}
        # For every separator assignment, minimize over all states at v.
        # One lookup per table includes the state at v. Start with the
        # sparse binary tests and discard incompatible states immediately.
        rows=[]
        for U,D in sorted(live,key=lambda d:len(d[0])):
            j=U.index(v)
            by_other={}
            for values,cost in D.items():
                key=values[:j]+values[j+1:]
                by_other.setdefault(key,{})[values[j]]=cost
            rows.append((tuple(pos[a] for a in U if a!=v),by_other))
        penalty={a:int(sum(a)%2!=p[v]) if mode=="distance" else 0 for a in domain}
        for t in product(domain,repeat=len(other)):
            tables=[]
            for indices,table in rows:
                lookup=table.get(tuple(t[i] for i in indices))
                if not lookup:break
                tables.append(lookup)
            else:
                best=None
                beststates=[]
                for a in min(tables,key=len) if tables else domain:
                    total=penalty[a]
                    for column in tables:
                        if a not in column:break
                        total+=column[a]
                    else:
                        if best is None or total<best:
                            best=total
                            beststates=[a]
                        elif total==best:beststates.append(a)
                if best is not None:
                    update[t]=best
                    if mode=="cut":preds[t]=beststates
        if not update:return None,[]
        factors.append((other,update))
        if mode=="cut":trace.append((v,other,preds))
    assert all(not scope for scope,D in factors)
    optimum=sum(D[()] for scope,D in factors)
    if mode!="cut":return optimum,[]
    # Reconstruct every cut attaining the optimum.
    assignments=[{}]
    for v,other,preds in reversed(trace):
        assignments=[q|{v:x} for q in assignments
                     for x in preds[tuple(q[i] for i in other)]]
    return optimum,[tuple(q[v] for v in range(len(g))) for q in assignments]


def main():
    txt=Path(__file__).with_name("Witness78.txt").read_text("ascii").splitlines()
    sides=tuple(map(int,txt[0].split()[2]))
    n=len(sides)
    rows=[tuple(map(int,r.split())) for r in txt[2:]]
    E=[(u,v) for u,v,c in rows]
    assert len(set(E))==len(E)==3*n//2 and set(sides)=={0,1}
    assert all(0<=u<v<n and c in (0,1) for u,v,c in rows)
    g=[sorted(b if a==v else a for a,b in E if v==a or v==b) for v in range(n)]
    assert all(len(N)==3 for N in g)
    seq,width=order(g)
    print("Vertices",n,"edges",len(E),"elimination width",width,flush=True)
    b,opts=eliminate(g,E,seq,"cut")
    assert len(opts)==len(set(opts)) and sides in opts
    assert all(sum(c[u]==c[v] for u,v in E)==b for c in opts)
    print("Bipartite index",b,"oriented maximum cuts",len(opts),flush=True)
    assert eliminate(g,E,seq,"tait")[0] is None
    print("No proper three-edge-coloring.",flush=True)
    costs=Counter()
    for c in opts:
        cost,_=eliminate(g,E,seq,"distance",c)
        costs[cost]+=1
    print("Minimum deviations and cut multiplicities",dict(costs))
    d=[0]*n
    for u,v,bit in rows:
        d[u]+=bit
        d[v]+=bit
    assert all(d[u]!=d[v] for u,v in E)
    err=sum(d[v]%2!=sides[v] for v in range(n))
    print("Saved witness deviations",err)
    assert (n,b,len(opts),costs,err)==(78,11,10,{8:10},8)
    print("Independent elimination checks passed.")


if __name__=="__main__":main()
