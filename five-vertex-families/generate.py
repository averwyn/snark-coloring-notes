from pathlib import Path
from itertools import combinations,product
L=5
sts=[(c,d,h) for c in range(2) for d in (c,c+1,c+2) for h in (range(L) if d%3 else [0])]
W=len(sts)
def getall():
    masks=[(1,'edge',frozenset((i,j) for i,(c,d,h) in enumerate(sts)
            for j,(a,b,q) in enumerate(sts) if c==a and d!=b and (not(d%3 and b%3) or h+q>=L)))]
    for line in Path("profiles.txt").read_text().splitlines():
        t,name,n,*q=line.split()
        assert len(q)==22
        r=frozenset((i,j) for i,m in enumerate(q) for j in range(W) if int(m)>>j&1)
        assert len(r)==int(n)
        masks.append((int(t),name,r))
    return sorted(masks,key=lambda z: len(z[2]))

from pysat.solvers import Solver
import sys,time
from functools import lru_cache
LUT=getall()
Rs=[x[2] for x in LUT]
words=[]
# coordinates sorted in local vertex adjacency order
for b in product(range(2),repeat=3):
    d=sum(b)
    for a in (product(range(L),repeat=3) if d%3 else [(0,0,0)]):
        if d%3 and (sum(a)!=L-1 or min(a)):continue
        words.append(tuple(sts.index((b[i],d,a[i])) for i in range(3)))
n=len(words);allset=(1<<n)-1
bags=[[sum(1<<j for j,w in enumerate(words) if w[i]==x) for x in range(W)] for i in range(3)]
buckets=[[tuple(j for j,w in enumerate(words) if w[i]==x) for x in range(W)] for i in range(3)]
@lru_cache(None)
def table(t,i,j,rev):
    rows=[0]*W
    for x,y in Rs[t]:
        if rev:x,y=y,x
        rows[x]|=bags[j][y]
    return tuple(rows[w[i]] for w in words)
def iterbits(v):
    while v:
        a=v&-v;v^=a;yield a.bit_length()-1
@lru_cache(None)
def covers(s,t):return tuple(i for i,r in enumerate(Rs) if (s,t) in r)
class Core:
    def __init__(self,g):
        self.kind=g
        if g=="tetrahedron":
            arcs=list(combinations(range(4),2))
        elif g=="prism":
            arcs=[(0,1),(0,2),(0,3),(1,2),(1,4),(2,5),(3,4),(3,5),(4,5)]
        elif g=="bipartite":
            arcs=list(product(range(3),range(3,6)))
        else:raise ValueError(g)
        g=list(range(2*len(arcs)//3))
        self.arcs=[]
        self.idx={}
        self.N=len(g)
        self.adj=[[] for _ in g]
        for a,(u,v) in enumerate(arcs):
            i=len(self.adj[u]);j=len(self.adj[v])
            self.arcs.append((u,v,i,j))
            self.idx[u,v]=self.idx[v,u]=a
            self.adj[u].append((v,a,i,j,False))
            self.adj[v].append((u,a,j,i,True))
        assert all(len(a)==3 for a in self.adj)
    def run(self,ts):
        adj=[[(v,table(ts[a],i,j,o)) for v,a,i,j,o in q] for q in self.adj]
        def f(cur,k):
            if not k:return [(d&-d).bit_length()-1 for d in cur]
            best=min(iterbits(k),key=lambda x:cur[x].bit_count())
            k^=1<<best
            for w in iterbits(cur[best]):
                h=cur.copy()
                for v,lut in adj[best]:
                    h[v]&=lut[w]
                    if not h[v]:break
                else:
                    h[best]=1<<w
                    z=f(h,k)
                    if z:return z
            return None
        first=sum(1<<i for i,w in enumerate(words) if sts[w[0]][0]==0)
        return f([first]+[allset]*(self.N-1),(1<<self.N)-1)
    def attack(self,rangeq,lim=500):
        from pysat.solvers import Glucose4
        solver=Glucose4()
        clauseset=[]
        class Save:
            def add_clause(self,c):
                clauseset.append(c)
                solver.add_clause(c)
            def __getattr__(self,n):return getattr(solver,n)
        S=Save()
        masks=[]
        T=list(rangeq);K=len(T);m=len(self.arcs)
        idx=lambda e,t:1+e*K+t
        for e in range(len(self.arcs)):
            S.add_clause([idx(e,t) for t in range(K)])
            for i,j in combinations(range(K),2):S.add_clause([-idx(e,i),-idx(e,j)])
        S.add_clause([idx(e,t) for t,i in enumerate(T) if not LUT[i][0] for e in range(m)])
        for u,v,w in combinations(range(self.N),3):
            if all(pair in self.idx for pair in ((u,v),(v,w),(u,w))):
                S.add_clause([-idx(self.idx[e],T.index(0)) for e in ((u,v),(v,w),(u,w))])
        clauses={}
        for loop in range(lim):
            if not S.solve():
                print('unsat',self.N,K,loop,len(clauses),flush=True)
                S.delete()
                with open(self.kind+".txt","w",encoding="ascii") as f:
                    for w in masks: print(*w,file=f)
                with open(self.kind+".cnf","w",encoding="ascii") as f:
                    print("p cnf",m*K+len(clauses),len(clauseset),file=f)
                    for row in clauseset:print(*row,0,file=f)
                with Glucose4(bootstrap_with=clauseset,with_proof=True) as prove:
                    assert not prove.solve()
                    r=prove.get_proof()
                    Path(self.kind+".rup").write_text("\n".join(r)+"\n",encoding="ascii")
                    print("proof",self.kind,len(clauseset),len(r),flush=True)
                return
            model=S.get_model()
            ts=[T[next(t for t in range(K) if model[idx(e,t)-1]>0)] for e in range(m)]
            w=self.run(ts)
            if w is None:
                print('FAIL',self.N,loop,ts,self.arcs,flush=True)
                print([LUT[i][1] for i in ts],flush=True)
                S.delete()
                return ts
            masks.append(w)
            cl=[]
            for e,(u,v,i,j) in enumerate(self.arcs):
                mask=covers(words[w[u]][i],words[w[v]][j])
                assert ts[e] in mask
                diff=tuple(t for t,a in enumerate(T) if a not in mask)
                if not diff:continue
                key=e,diff
                if key not in clauses:
                    r=K*m+1+len(clauses)
                    clauses[key]=r
                    S.add_clause([-r]+[idx(e,t) for t in diff])
                cl.append(clauses[key])
            S.add_clause(cl)
        S.delete()
        print('pending',self.N,K,lim,ts,len(clauses),flush=True)
if __name__=='__main__':
    print('relations',len(LUT),'states',n,flush=True)
    for kind in sys.argv[1:]:
        C=Core(kind)
        C.attack(range(len(LUT)),150000)
