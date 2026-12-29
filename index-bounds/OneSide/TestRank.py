# SPDX-License-Identifier: MIT
"""Independent rank test by subsets and direct verification on two graph families."""
from collections import Counter
from random import Random
from MixedRank import construct, components
from Simultaneous import solve

if not __debug__:
    raise SystemExit("Assertions required.")

rng=Random(51103)


class Sample:
    def __init__(self):
        self.g=[]
        self.p=[]
        self.blocks=[]
        self.labels=[]

    def vertex(self,side):
        self.g.append(set())
        self.p.append(side)
        return len(self.g)-1

    def link(self,x,y):
        assert x!=y and y not in self.g[x]
        self.g[x].add(y)
        self.g[y].add(x)

    def single(self,q,change):
        # Every contact is in side one. Subdivide a cubic cycle with opposite chords.
        # At size three use a triple edge before subdivision.
        n=2*q//3
        assert n>=2 and 3*n==2*q
        X=[self.vertex(0) for _ in range(n)]
        pairs=[(i,(i+1)%n) for i in range(n)]+[(i,i+n//2) for i in range(n//2)]
        Y=[]
        for i,j in pairs:
            z=self.vertex(1)
            self.link(z,X[i])
            self.link(z,X[j])
            Y.append(z)
        if change:
            # Replace X[0] by a cube minus one vertex.
            a=X[0]
            neighbors=sorted(self.g[a])
            for z in neighbors:self.g[z].remove(a)
            self.g[a].clear()
            nodes={7:a}
            for v in range(1,7):
                nodes[v]=self.vertex(1-v.bit_count()%2)
            for v in range(1,8):
                for i in (1,2,4):
                    if v^i>v:self.link(nodes[v],nodes[v^i])
            for z,v in zip(neighbors,(1,2,4)):self.link(z,nodes[v])
        self.blocks.append(set(Y))
        return Y

    def ring(self,t):
        assert t>=2
        a=[self.vertex(i%2) for i in range(2*t)]
        for i,x in enumerate(a):self.link(x,a[i-1])
        self.blocks.append(set(a))
        return a

    def path(self,side,contacts):
        # One matching edge, or two joined by a crossing.
        assert len(contacts) in (4,6)
        values=[side,side] if len(contacts)==4 else [side,side,1-side,1-side]
        a=[self.vertex(p) for p in values]
        for i in range(1,len(a)):self.link(a[i-1],a[i])
        for x,y in zip([a[0]]+a+[a[-1]],contacts):
            assert self.p[x]!=self.p[y]
            self.link(x,y)
        self.labels.append(set(contacts))

    def full(self):
        # Directly rule out every nontrivial left-kernel vector except the all-ones vector.
        for mask in range(1,2**(len(self.blocks)-1)):
            U=set().union(*(c for i,c in enumerate(self.blocks) if mask>>i&1))
            if all(len(U&L)%2==0 for L in self.labels):return False
        return True

    def check(self,stats,required=True,extra=False):
        assert all(len(ns)==3 for ns in self.g)
        for flip in [0,1]:
            cut=[x^flip for x in self.p]
            ans=solve(self.g,cut,max_changes=5) if extra else construct(self.g,cut)
            if ans is None:
                assert not required
                stats["inconclusive"]+=1
                continue
            weights,branch=ans
            total=[0]*len(self.g)
            assert len(weights)*2==3*len(self.g)
            for (u,v),b in weights.items():
                assert b in [0,1] and u<v and u in self.g[v] and v in self.g[u]
                total[u]+=b
                total[v]+=b
            for u,ns in enumerate(self.g):
                assert all(total[u]!=total[v] for v in ns)
            stats[len(branch) if extra else branch]+=1


def one_side():
    stats=Counter()
    extra=Counter()
    disconnected=0
    excluded=0
    for sizes in [(3,3,3,3),(6,6),(3,9),(3,6,3),(6,6,6,6),(3,6,9,6),
                  (6,9,9,12),(3,3,6,9,12,15)]:
        for trial in range(64):
            s=Sample()
            pts=[y for i,q in enumerate(sizes) for y in s.single(q,i==0 and trial%2)]
            rng.shuffle(pts)
            for h in range(0,len(pts),4):s.path(0,pts[h:h+4])
            if s.full():s.check(stats)
            else:excluded+=1
            if len(components(s.g,range(len(s.g))))==1:s.check(extra,False,True)
            else:disconnected+=1
    # Force a basis-only instance and require a parity change.
    s=Sample()
    center=s.single(3,True)
    for a in center:s.path(0,[a]+s.single(3,False))
    assert s.full() and construct(s.g,s.p)[1]=="exchange"
    s.check(stats)
    print("Single side",dict(stats),"rank-deficient layouts skipped",excluded)
    print("Changes on connected samples",dict(extra),"disconnected graphs omitted",disconnected)
    assert all(stats[b] for b in ("ordinary","exchange","outside"))


def crossings():
    stats=Counter()
    extra=Counter()
    disconnected=0
    excluded=0
    for t in [1,2,3,4,5]:
        n=4+3*t
        for trial in range(60):
            s=Sample()
            cells=[]
            left=n
            while left>=4:
                r=rng.randrange(2,min(left-2,6)+1)
                cells+=s.ring(r)
                left-=r
            cells+=s.ring(left)
            sides=[[x for x in cells if s.p[x]==v] for v in (0,1)]
            for side in sides:rng.shuffle(side)
            for v in (0,1):s.path(1-v,[sides[v].pop() for _ in range(4)])
            for _ in range(t):
                s.path(0,[sides[v].pop() for v in (1,1,1,0,0,0)])
            assert not any(sides)
            if s.full():s.check(stats,False)
            else:excluded+=1
            if len(components(s.g,range(len(s.g))))==1:s.check(extra,False,True)
            else:disconnected+=1
    print("Both sides with crossings",dict(stats),"rank-deficient layouts skipped",excluded)
    print("Changes on connected samples",dict(extra),"disconnected graphs omitted",disconnected)
    assert stats["outside"] and stats["ordinary"]


def leaves():
    counts=Counter()
    # Cubic graphs from a one-sided cut with a vertex of H of degree <= 1.
    for m in (3,6,9):
        made=0
        trials=0
        while made<40 and trials<50000:
            trials+=1
            s=Sample()
            base=3*m
            x=[s.vertex(0) for _ in range(base)]
            y=[s.vertex(1) for _ in range(base+4*m//3)]
            ids=y*3
            rng.shuffle(ids)
            groups=[ids[3*i:3*i+3] for i in range(base)]
            tail=ids[3*base:]
            sets=[tail[i:i+4] for i in range(0,len(tail),4)]
            if any(len(set(g))!=len(g) for g in groups+sets):continue
            if len(set(tail))==len(tail):continue
            for v,ns in zip(x,groups):
                for w in ns:s.link(v,w)
            for group in sets:s.path(0,group)
            if len(components(s.g,range(len(s.g))))!=1:continue
            s.check(counts,False,True)
            made+=1
        assert made==40
    print("Changes with leaves or isolated vertices",dict(counts))


if __name__=="__main__":
    one_side()
    crossings()
    leaves()
    print("All constructed edge assignments passed the independent sum test.")
