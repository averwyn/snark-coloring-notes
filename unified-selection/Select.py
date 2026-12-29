# SPDX-License-Identifier: MIT
"""Theorems 1, 2 and 4. All vertices are indexed from zero, edges stored smaller end first."""
from Affine import solve, marked_count, sums
from Optimal import graph, conn, assemble, cuts
from Rank import basis

def combine(columns,d):
    pivots={}
    for j,x in enumerate(columns):
        word=1<<j
        while x:
            k=x.bit_length()-1
            if k not in pivots:
                pivots[k]=(x,word)
                break
            a,b=pivots[k]
            x^=a
            word^=b
    word=0
    while d:
        k=d.bit_length()-1
        if k not in pivots:return None
        a,b=pivots[k]
        d^=a
        word^=b
    return word

class Cut:
    def __init__(self,p,E):
        n=len(p)
        g=graph(range(n),E)
        assert conn(g) and all(len(N)==3 for N in g.values()) and set(p)<={0,1}
        M=[(u,v) for u,v in E if p[u]==p[v]]
        D={u for e in M for u in e}
        assert len(D)==2*len(M) and all(len(g[v]&D)<=1 for v in g)
        H=set(g)-D
        assert H
        left=H.copy()
        blocks=[]
        e={}
        d=0
        while left:
            q=[left.pop()]
            for u in q:
                e[u]=1<<len(blocks)
                for v in g[u]&left:
                    left.remove(v)
                    q.append(v)
            if sum(p[x] for x in q)%2:d^=e[q[0]]
            blocks.append(set(q))
        a={u:0 for u in D}
        for u in D:
            for v in g[u]&H:a[u]^=e[v]
        P={edge:a[edge[0]]^a[edge[1]] for edge in M}
        for u,v in M:d^=a[v]
        self.g,self.M,self.D,self.H=g,M,D,H
        self.p,self.E,self.a,self.P,self.d,self.blocks,self.e=p,E,a,P,d,blocks,e

    def feasible(self,Z):
        r=[t^(i in Z) for i,t in enumerate(self.p)]
        count,w=solve(self.E,r)
        assert count==marked_count(self.E,r)
        if count:
            vals=sums(len(r),self.E,w)
            assert all(vals[x]!=vals[y] for x,y in self.E)
            return Z,w
        return None

    def distance(self):
        # Exponential in the smaller of row count and label count in general.
        space={self.d}
        for x in self.P.values():space|={x^y for y in space}
        return min(q.bit_count() for q in space)

    def single(self):
        # Exact search for a terminal or interior correction, also with bridges.
        if sum(self.p)%2==0:return self.feasible(set())
        for x in self.g:
            if x in self.D or not self.g[x]&self.D:
                result=self.feasible({x})
                if result:return result
        return None

    def joint(self,designated,centers,fixed=None):
        """Map each active terminal U to its contact a. List interior centers.
        fixed maps any other label (u,v), u<v, to the common attachment bit at u.
        The remaining ordinary orientations are free. None means inconclusive.
        Invalid choices of reserved sets raise AssertionError.
        """
        fixed=fixed or {}
        assert set(fixed)<=set(self.M) and set(fixed.values())<={0,1}
        assert set(designated)<=self.D
        g,p,H=self.g,self.p,self.H
        Z=set()
        occupied=set()
        def reserve(R):
            assert not R&occupied and all(not g[x]&occupied for x in R)
            occupied.update(R)
        def star(z):
            N=g[z]&H
            assert z in H and all(g[y]<=H for y in N)
            reserve({z}|N)
        d=self.d
        columns=[]
        options=[]
        for edge in self.M:
            u,v=edge
            if u in designated or v in designated:
                assert edge not in fixed
                if v in designated:u,v=v,u
                assert v not in designated
                a=designated[u]
                assert a in g[u]&H
                b,=(g[u]&H)-{a}
                if p[u]^(u>v):d^=self.P[edge]
                for t in sorted(g[v]&H):reserve({t})
                star(a)
                options.append((len(columns),v,a))
                columns.extend((self.e[a],self.e[b]))
            elif edge in fixed:
                if fixed[edge]:d^=self.P[edge]
            else:
                columns.append(self.P[edge])
        singles=[]
        for z in centers:
            assert g[z]<=H
            star(z)
            singles.append((len(columns),z))
            columns.append(self.e[z])
        # All contacts of free labels remain. Refined components may be split.
        free=[(u,v) for u,v in self.M if u not in designated and v not in designated and (u,v) not in fixed]
        units={}
        count=0
        for block in self.blocks:
            live=block-occupied
            assert live
            while live:
                q=[live.pop()]
                for u in q:
                    units[u]=1<<count
                    for v in g[u]&live:
                        q.append(v)
                        live.remove(v)
                count+=1
        refined=[]
        for u,v in free:
            col=0
            for x in (g[u]|g[v])&H:
                col^=units[x]
            refined.append(col)
        gain=basis(refined)-basis([self.P[l] for l in free])
        assert gain==count-len(self.blocks),"unresolved component equations"
        word=combine(columns,d)
        if word is None:return None
        for j,v,a in options:
            state=(word>>j)&3
            if state:Z.add(v)
            if state==3:Z.add(a)
        for j,z in singles:
            if (word>>j)&1:Z.add(z)
        answer=self.feasible(Z)
        assert answer
        return answer

def separated():
    # A and B are joined by the two pinned ports 9 and 10 only.
    groups=[(0,4),(1,5),(6,7),(5,6),(0,2),(0,3),(1,2),(1,3),(2,3),
            (4,8),(5,8),(7,8),(4,6,7)]
    p=[0]*9+[1]*13+[0]*6
    E={(x,j) for j,W in enumerate(groups,9) for x in W}
    for u,xs,ys in ((22,(11,12),(9,10)),(24,(13,14),(15,18)),(26,(16,17),(19,20))):
        E.add((u,u+1))
        E.update((x,u) for x in xs)
        E.update((y,u+1) for y in ys)
    P=Cut(p,sorted(E))
    assert len(P.blocks)==1 and P.distance()==1
    assert not conn({v:P.g[v]&P.H for v in P.H},[9,10])
    assert P.joint({22:11},[])[0]=={23}
    print("Order 28: two surviving components, rank gain 1, terminal 23 alone.")

def demo():
    separated()
    for m in (1,2,3,5,12):
        p,E,blocks=assemble(m,cuts()[0])
        problem=Cut(p,E)
        assert len(problem.blocks)==2*m+3 and basis(problem.P.values())==1
        assert problem.distance()==2*m
        for k in range(m+1):
            labels={34+36*m+6*j:blocks[2*j][12] for j in range(k)}
            centers=[x[16] for x in blocks[2*k:]]
            Z,w=problem.joint(labels,centers)
            assert len(Z)==2*m and len(Z&problem.D)==k
            assert len({x for x in Z-problem.D if problem.g[x]&problem.D})==k
        print("order",len(p),"rank 1, defect distance",problem.distance(),"joint choices",m+1)

if __name__=="__main__":
    demo()
