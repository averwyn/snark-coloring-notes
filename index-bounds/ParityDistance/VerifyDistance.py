# SPDX-License-Identifier: MIT
"""Check the distance construction for all orientations, six choices of f and both joins."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import argparse
import sys

if not __debug__:
    raise SystemExit("Assertions must be enabled.")


def edge(x,y):
    assert x!=y
    return (x,y) if x<y else (y,x)


def graph(n,E):
    g=[set() for _ in range(n)]
    for a,b in E:
        assert 0<=a<b<n and b not in g[a]
        g[a].add(b)
        g[b].add(a)
    assert all(len(R)==3 for R in g)
    assert all(not g[u]&g[v] for u,v in E)
    # Iterative depth-first search with lowlink tests on tree edges.
    times={0:0}
    low={0:0}
    stack=[(0,-1,iter(g[0]))]
    while stack:
        v,parent,ns=stack[-1]
        u=next(ns,None)
        if u is None:
            stack.pop()
            if parent!=-1:
                assert low[v]<=times[parent], "bridge"
                low[parent]=min(low[parent],low[v])
        elif u!=parent:
            if u in times:low[v]=min(low[v],times[u])
            else:
                times[u]=low[u]=len(times)
                stack.append((u,v,iter(g[u])))
    assert len(times)==n
    return g


def has_tait(g):
    # Each perfect matching must leave an even-cycle cover in a Tait coloring.
    n=len(g)
    partner=[-1]*n
    def extend():
        try:u=partner.index(-1)
        except ValueError:
            colors={}
            for v in range(n):
                if v in colors:continue
                colors[v]=0
                todo=[v]
                for a in todo:
                    for b in g[a]-{partner[a]}:
                        if b not in colors:
                            colors[b]=1-colors[a]
                            todo.append(b)
                        elif colors[b]==colors[a]:return False
            return True
        for v in g[u]:
            if partner[v]!=-1:continue
            partner[u]=v
            partner[v]=u
            if extend():return True
            partner[u]=partner[v]=-1
        return False
    return extend()


def deviations(n,E,p,w):
    assert set(w)==E and set(w.values())<=set((0,1))
    d=[0]*n
    for (u,v),b in w.items():
        d[u]+=b
        d[v]+=b
    assert all(d[a]!=d[b] for a,b in E)
    return {v for v in range(n) if d[v]%2!=p[v]}


def cuts(n,E):
    best=len(E)+1
    opts=[]
    for p in product((0,1),repeat=n):
        cost=sum(p[i]==p[j] for i,j in E)
        if cost<best:
            opts=[]
            best=cost
        if cost==best:opts.append(p)
    return best,opts


def small():
    # Replace vertex 9 of the disjoint-pairs model on vertices 0..9.
    pairs=list(combinations(range(5),2))
    P={(u,v) for u,v in combinations(range(10),2) if set(pairs[u]).isdisjoint(pairs[v])}
    g=graph(10,P)
    assert not has_tait(g)
    z=9
    out=sorted(g[z])
    ports=dict(zip(out,(9,10,11)))
    inner=[(v,w) for v in range(9,12) for w in (12,13)]
    Q={e for e in P if z not in e}|set(ports.items())|set(inner)
    assert not has_tait(graph(14,Q))
    c,pc=cuts(10,P)
    d,qc=cuts(14,Q)
    assert (c,d,len(pc),len(qc))==(3,3,10,10)
    for f in inner:
        b,punc=cuts(14,Q-{f})
        restored=[p for p in punc if p[f[0]]!=p[f[1]]]
        assert b==3 and len(punc)==12 and set(restored)==set(qc)
    print("P and Q: 10 oriented maximum cuts each, no Tait coloring.")
    print("Each of six Q-f: 12 oriented maximum cuts, 10 restore f as crossing.")
    weights={}
    count=Counter()
    for p in pc:
        M={e for e in P if p[e[0]]==p[e[1]]}
        D=set().union(*M)
        I=set(range(10))-D
        side=p[min(D)]
        q=p[:9]+(p[z],)*3+(1-p[z],)*2
        assert q in qc
        for root in sorted(I):
            w={e:side for e in M}
            for u in D:
                for v in g[u]&I:w[edge(u,v)]=side^int(root in g[u])
            assert not deviations(10,P,p,w)
            base={e:a for e,a in w.items() if z not in e}
            for v,port in ports.items():base[v,port]=w[v,z]
            sols=[]
            for bits in product((0,1),repeat=6):
                ext=base|dict(zip(inner,bits))
                sums=[0]*14
                for (a,b),x in ext.items():
                    sums[a]+=x
                    sums[b]+=x
                if any(sums[j]%2!=q[j] for j in range(14)):continue
                if any(sums[u]==sums[v] for u,v in Q):continue
                sols.append(ext)
            assert len(sols)==(2 if z in D else 4)
            count[len(sols)]+=1
            weights.setdefault(q,sols[0])
    assert count=={2:24,4:16} and set(weights)==set(qc)
    print("All 40 root choices lift: 24 with two fillings, 16 with four.")
    return Q,inner,weights


def ring(k):
    assert k>=2 and not k%2
    p=[]
    w={}
    cycles=[]
    expected=set()
    uncut=set()
    # Each table entry is its bit for b_i=0 and for b_i=1.
    for i in range(k):
        p.extend([0]*3+[1]*3)
        r=6*i
        for x,y,table in ((0,0,(0,1)),(0,1,(0,1)),(0,2,(0,0)),(1,0,(1,1)),
                          (1,1,(1,1)),(2,0,(0,1)),(2,2,(0,0))):
            w[r+x,r+3+y]=table[i%2]
    for i in range(k):
        u=6*k+2*i
        v=u+1
        p.extend([i%2]*2)
        w[u,v]=1-i%2
        uncut.add((u,v))
        expected.add(u if i%2 else v)
        for j in (i,(i+1)%k):
            a,b,c=(1,3,2) if i%2 else (4,0,5)
            r=6*j
            w[r+a,u]=0 if i%2 else j%2
            w[r+c,v]=j%2 if i%2 else 1
            cycles.append([u,r+a,r+b,r+c,v])
    E=set(w)
    graph(8*k,E)
    assert deviations(8*k,E,p,w)==expected
    counts=Counter()
    for C in cycles:
        assert len(C)==len(set(C))==5
        counts.update(edge(u,v) for u,v in zip(C,C[1:]+C[:1]))
    assert set(counts)<=E-{(0,3)} and max(counts.values())==2
    assert {e for e in counts if counts[e]==2}==uncut
    # Check the second alternating phase independently.
    other=dict(w)
    for i in range(k):
        for a,b in ((0,3),(0,4),(2,3)):other[6*i+a,6*i+b]^=1
        for j in (i,(i+1)%k):
            x=6*k+2*i+i%2
            y=6*j+(2 if i%2 else 4)
            other[y,x]^=1
    assert deviations(8*k,E,p,other)==expected
    return p,[w,other],expected


def local_table():
    seen=set()
    for a,b,c,d,m,t in product((0,1),repeat=6):
        x=a+b+m
        y=c+d+m
        if x==y:continue
        errors=int(x%2!=t)+int(y%2!=t)
        even=int((a+c)%2==0)+int((b+d)%2==0)
        assert even==int(errors==1)
        seen.add((errors,even))
    assert seen=={(0,0),(1,1),(2,0)}


def verify(k,Q,inner,weights,save):
    n=8*k+14
    r=n-14
    rp,phases,expected=ring(k)
    total=0
    for f,swap in product(inner,(0,1)):
        x,y=f[::1-2*swap]
        joins=[(0,r+x),(3,r+y)]
        E=(set(phases[0])-{(0,3)})|{(r+a,r+b) for a,b in Q-{f}}|set(joins)
        graph(n,E)
        for q,W in weights.items():
            flip=q[x]^1
            p=[u^flip for u in rp]+list(q)
            assert all(p[a]!=p[b] for a,b in joins)
            assert sum(p[a]==p[b] for a,b in E)==k+3
            bit=W[f]
            R=phases[bit^flip]
            w={e:t^flip for e,t in R.items() if e!=(0,3)}
            w.update({(r+a,r+b):t for (a,b),t in W.items() if (a,b)!=f})
            w.update({e:bit for e in joins})
            assert deviations(n,E,p,w)==expected and len(expected)==k
            if k==8 and total==0:
                data="# sides "+"".join(str(v) for v in p)+"\n# u v bit\n"
                data+="".join(f"{a} {b} {w[a,b]}\n" for a,b in sorted(E))
                file=Path(__file__).with_name("Witness78.txt")
                if save:file.write_text(data,encoding="ascii")
                assert data==file.read_text(encoding="ascii")
            total+=1
    assert total==120
    print(k,n,len(E),k+3,len(expected),total)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--k",type=int,nargs="+",default=[2,4,6,8,10,16,32,64,128])
    parser.add_argument("--write",action="store_true",help="regenerate Witness78.txt at k=8")
    args=parser.parse_args()
    local_table()
    Q,inner,weights=small()
    print("k order edges index deviations oriented_cases")
    for k in args.k:verify(k,Q,inner,weights,args.write)
    print("All distance checks passed.")
