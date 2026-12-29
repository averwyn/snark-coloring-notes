# SPDX-License-Identifier: MIT
"""Independent exhaustive checks for the families in Deep.md. No dependencies."""
from collections import Counter
from itertools import product
from functools import lru_cache

INF = 10**6
leaf_names = "yapqtuvrs"
leaf_edges = ("yp", "yq", "pt", "tu", "uv", "vq", "pr", "ra", "qs", "sa")
base_sides = dict(zip(leaf_names, (1,0,0,0,1,0,1,1,1)))
contacts = "tuvrs"

def table():
    return {i:INF for i in product(range(2),range(2),range(4),range(4))}

def offer(t,l,r,x,y,cost):
    for sx,sy in product(range(4),repeat=2):
        if sx != x and sy != y:
            key = l,r,sx,sy
            t[key] = min(t[key],cost)

@lru_cache(None)
def block(n,c,mode):
    t = table()
    if n == 0:
        side = {v:b^c for v,b in base_sides.items()}
        for bits in product(range(2),repeat=len(leaf_edges)+2):
            l,r=bits[-2:]
            sums = {v:int(v in contacts)*(1-c) for v in leaf_names}
            sums["y"]+=l
            sums["a"]+=r
            for (a,b),x in zip(leaf_edges,bits):
                sums[a]+=x
                sums[b]+=x
            if any(sums[a]==sums[b] for a,b in leaf_edges):continue
            if mode=="actual" and any(sums[v]==1-side[v]+2*(1-c) for v in contacts):continue
            if mode=="interior" and any(sums[v]%2!=side[v] for v in contacts):continue
            cost=sum((sums[v]%2)!=side[v] for v in leaf_names)
            offer(t,l,r,sums["y"],sums["a"],cost)
        return t
    t1,t2=block(n-1,1-c,mode),block(n-1,c,mode)
    for l,r,yq,qb,ba,i,j,k,h in product(range(2),repeat=9):
        y,q,b,a=l+yq+i,yq+qb+j,qb+ba+h,ba+r+k
        if y==q or q==b or b==a:continue
        cost=t1[i,j,y,q]+t2[k,h,a,b]+sum(z%2!=p for z,p in zip((y,q,b,a),(1-c,c,1-c,c)))
        offer(t,l,r,y,a,cost)
    return t

def minimum(n,mode):
    t=block(n,0,mode)
    best=INF
    for xz,u,v,w,z in product(range(2),repeat=5):
        a,b=xz+u+w,xz+v+z
        if a==b:continue
        best=min(best,t[u,v,a,b]+t[w,z,a,b]+a%2+(1-b%2))
    return best if best<INF else "impossible"

class Graph:
    def __init__(self,n):
        self.p=[]
        self.adj=[]
        self.fixed={}
        self.labels=[]
        self.witnesses=[]
        self.centres=[]
        self.depth=n
        x,z=self.add(0),self.add(1)
        self.edge(x,z)
        self.attach(n,x,z)
        self.attach(n,x,z)
    def add(self,c):
        self.p.append(c)
        self.adj.append(set())
        return len(self.p)-1
    def edge(self,a,b):
        assert a!=b and b not in self.adj[a]
        self.adj[a].add(b)
        self.adj[b].add(a)
    def attach(self,n,x,z):
        c=self.p[x]
        if n==0:
            if c==0:self.centres.append(x)
            v={w:self.add(base_sides[w]^c) for w in leaf_names}
            for a,b in leaf_edges:self.edge(v[a],v[b])
            self.edge(x,v["y"])
            self.edge(z,v["a"])
            for a in contacts:self.fixed[v[a]]=1-c
        else:
            y,q,b,a=[self.add(t^c) for t in (1,0,1,0)]
            for i,j in ((x,y),(y,q),(q,b),(b,a),(a,z)):self.edge(i,j)
            self.attach(n-1,y,q)
            self.attach(n-1,a,b)
    def neighbors(self):
        for v,row in enumerate(self.adj):
            for w in row:
                if v<w:yield v,w
    def distances(self,s,edge=None):
        d={s:0}
        order=[s]
        for u in order:
            for v in self.adj[u]:
                if edge in ((u,v),(v,u)):continue
                if v not in d:
                    order.append(v)
                    d[v]=d[u]+1
        return d
    def check_graph(self,wrapped):
        assert all(len(row)==3-int(not wrapped and i in self.fixed) for i,row in enumerate(self.adj))
        assert len(self.distances(0))==len(self.adj)
        # No bridge. Girth checked independently by shortest alternate paths.
        girth=min(self.distances(a,(a,b))[b]+1 for a,b in self.neighbors())
        if wrapped:
            assert len(self.p)==96*2**self.depth-6 and girth==5
            assert len(self.witnesses)==len(self.fixed)==len(self.labels)
            assert {(a,b) for a,b in self.neighbors() if self.p[a]==self.p[b]}==set(self.labels)
            D={v for e in self.labels for v in e}
            assert all(len(row&D)<=1 for row in self.adj)
            used=set()
            for cycle in self.witnesses:
                assert len(cycle)==len(set(cycle))==5
                for a,b in zip(cycle,cycle[1:]+cycle[:1]):
                    pair=min(a,b),max(a,b)
                    assert b in self.adj[a] and pair not in used
                    used.add(pair)
        else:
            assert girth==6 and len(self.p)==26*2**self.depth-6
            assert all(self.p[a]!=self.p[b] for a,b in self.neighbors())
            assert len(self.fixed)==10*2**self.depth
            distances=self.distances(0)
            assert min(distances[v] for v in self.fixed)==3+self.depth

    def wrap(self):
        for c in (0,1):
            group=[v for v in self.fixed if self.p[v]==c]
            assert len(group)%2==0
            for s in range(0,len(group),2):
                v=[self.add(1-c) for _ in range(4)]
                z={}
                for ij in ("01","02","03","12","13","23"):
                    z[ij]=self.add(c)
                    for j in ij:self.edge(v[int(j)],z[ij])
                for contact,(d,e,f,k) in zip(group[s:s+2],[("01","02","13",0),("23","03","12",3)]):
                    t,u=self.add(1-c),self.add(1-c)
                    self.labels.append((t,u))
                    for a,b in ((t,u),(t,contact),(t,z[d]),(u,z[e]),(u,z[f])):self.edge(a,b)
                    self.witnesses.append((t,u,z[e],v[k],z[d]))

    def single(self,v):
        # For exactly one exception, a same-parity vertex with at least
        # two same-parity neighbors must be saturated. Then test the
        # forced incident bits and remaining connected parity systems.
        fixed={}
        def fix(a,b,t):
            if (a,b) in fixed and fixed[a,b]!=t:raise ValueError
            fixed[a,b]=fixed[b,a]=t
        try:
            for a,t in self.fixed.items():fix(a,-1,t)
            c=self.p[v]
            for w in self.adj[v]:
                fix(v,w,1-c)
                for x in self.adj[w]-{v}:fix(w,x,c)
                if w in self.fixed:fix(w,-1,c)
            if v in self.fixed:fix(v,-1,1-c)
        except ValueError:return "bit conflict"
        unseen=set(range(len(self.adj)))
        while unseen:
            u=unseen.pop()
            todo=[u]
            parity=0
            for x in todo:
                parity^=self.p[x]^(x==v)
                for y in self.adj[x]|({-1} if x in self.fixed else set()):
                    if (x,y) in fixed:parity^=fixed[x,y]
                    elif y in unseen:
                        unseen.remove(y)
                        todo.append(y)
            if parity:return "parity conflict"
        return "works"

    def new_roles(self,terminal=False):
        # Build and check every bit of the one-exception assignment
        # in Simultaneous.md on the cubic completion.
        x=self.centres[-1]
        weight={}
        def put(a,b,bit):
            assert b in self.adj[a] and bit in (0,1)
            assert (a,b) not in weight or weight[a,b]==bit
            weight[a,b]=weight[b,a]=bit
        c=next(v for v in self.fixed if self.p[v]==1)
        for t,u in self.labels:
            if terminal and c in self.adj[t]:continue
            put(t,u,self.p[t])
            for v in self.adj[t]-{u}:put(t,v,0)
            for v in self.adj[u]-{t}:put(u,v,1)
        assert self.p[x]==0
        target=self.p.copy()
        if terminal:
            t,u=next((t,u) for t,u in self.labels if c in self.adj[t])
            put(t,u,1)
            for v in self.adj[t]-{u}:
                put(t,v,1)
                for a in self.adj[v]-{t}:put(v,a,0)
            for i,v in enumerate(sorted(self.adj[u]-{t})):put(u,v,i)
            x=t
        else:
            for w in self.adj[x]:
                put(x,w,1)
                for a in self.adj[w]-{x}:put(w,a,0)
        target[x]=1
        unseen=set(range(len(target)))
        while unseen:
            root=unseen.pop()
            order=[root]
            parent={}
            for v in order:
                for w in sorted(self.adj[v]):
                    if (v,w) in weight:continue
                    if w in unseen:
                        unseen.remove(w)
                        parent[w]=v
                        order.append(w)
                    elif parent.get(v)!=w:
                        put(v,w,0)
            for v in reversed(order[1:]):
                w=parent[v]
                b=sum(weight[v,z] for z in self.adj[v]-{w})%2
                put(v,w,b^target[v])
        sums=[sum(weight[v,w] for w in row) for v,row in enumerate(self.adj)]
        assert [n%2 for n in sums]==target
        assert all(sums[u]!=sums[v] for u,v in self.neighbors())
        assert len(weight)==3*len(self.p)
        return x

if __name__=="__main__":
    if not __debug__:raise SystemExit("Assertions must be enabled.")
    for n in range(4):
        g=Graph(n)
        g.check_graph(False)
        counts=Counter(g.single(v) for v in range(len(g.p)))
        assert counts["works"]==0
        vals=[minimum(n,mode) for mode in ("free","actual","interior")]
        assert vals==[3,"impossible","impossible"]
        print("depth",n,"vertices",len(g.p),"failures",dict(counts),"minimum",vals)
        g.wrap()
        g.check_graph(True)
        print("cubic completion",len(g.p),"maximum cut certified by",len(g.labels),
              "disjoint odd cycles, sole exceptions (ordinary, corrected)",g.new_roles(),g.new_roles(True))
