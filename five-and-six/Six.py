# SPDX-License-Identifier: MIT
"""A rank h-2 test graph. Zero-based integer labels. No external packages."""
from itertools import combinations, product
from Affine import solve, marked_count

def edge(u,v):
    assert u!=v
    return (min(u,v),max(u,v))

class Model:
    def __init__(self):
        self.p=[]
        self.E=set()
        self.z={}
        self.protected=set()

    def add(self,c):
        self.p.append(c)
        return len(self.p)-1

    def connect(self,u,v):
        e=edge(u,v)
        assert e not in self.E
        self.E.add(e)

    def triple(self,r,k):
        # Ports t[0..2], extra center t[3] for a punctured cube.
        t=[self.add(r) for _ in range(k+1)]
        b=[self.add(1-r) for _ in range(k)]
        for i,j in product(range(k+1),range(k)):
            if k==2 or i!=j:self.connect(t[i],b[j])
        if k==2:
            paths=[[t[i],b[0],t[j]] for i,j in combinations(range(3),2)]
            free=edge(t[0],b[1])
        else:
            paths=[[t[i],b[3-i-j],t[j]] for i,j in combinations(range(3),2)]
            free=edge(t[3],b[0])
        for path in paths:self.retain(path)
        return t[:3],free,paths

    def retain(self,path):
        for v,w in zip(path,path[1:]):
            assert edge(v,w) in self.E
            self.protected.add(edge(v,w))

    def splice(self,e,f):
        assert e in self.E-self.protected and f in self.E-self.protected and not set(e)&set(f)
        self.E.remove(e)
        self.E.remove(f)
        a,b=e
        c,d=f
        if self.p[a]==self.p[c]:c,d=d,c
        assert self.p[a]!=self.p[c] and self.p[b]!=self.p[d]
        self.connect(a,c)
        self.connect(b,d)
        return edge(a,c)

    def label(self,key,u,v):
        assert len(set(u+v))==4
        r=self.p[u[0]]
        assert all(self.p[x]==r for x in u+v)
        s,t=self.add(1-r),self.add(1-r)
        self.connect(s,t)
        for a,ports in [(s,u),(t,v)]:
            for x in ports:self.connect(a,x)
        self.z[key]=(s,t)

    def bottom(self):
        x=[self.add(0) for _ in range(3)]
        y=[self.add(1) for _ in range(3)]
        for i,j in product(range(3),repeat=2):
            if i!=j or i==2:self.connect(x[i],y[j])
        self.retain([x[0],y[2],x[1]])
        return [x[0],y[0],y[1],x[1]]

    def six(self):
        t=[[self.add(0) for _ in range(2)] for _ in range(3)]
        b=[self.add(1) for _ in range(4)]
        for i in range(3):
            self.connect(b[i],t[i][0])
            self.connect(b[i],t[i][1])
            self.connect(b[i],t[(i+1)%3][0])
            self.connect(b[3],t[i][1])
            self.retain([t[i][0],b[i],t[i][1]])
        return t,edge(t[0][1],b[3])

    def seed(self):
        # Replace each vertex 4,...,9 of the Petersen skeleton by a cube minus a vertex.
        a=[self.add(1) for _ in range(4)]
        tips=[]
        for i,(k,l) in enumerate(((0,1),(2,3),(0,2),(1,3),(0,3),(1,2))):
            ports,f,_=self.triple(0,3)
            if i==0:free=f
            self.connect(a[k],ports[0])
            self.connect(a[l],ports[1])
            tips.append(ports[2])
        for i in range(3):
            e=tips[2*i],tips[2*i+1]
            self.connect(*e)
            self.z['P'+str(i)]=e
        return free

def graph(extra=0,seed=True):
    g=Model()
    a,b=g.bottom(),g.bottom()
    t,s=g.six()
    v2,f,_=g.triple(1,3)
    socket=g.splice(s,f)
    u1,s,_=g.triple(1,2)
    v0,f,_=g.triple(0,3)
    g.splice(s,f)
    v1,s,_=g.triple(1,2)
    u2,f,_=g.triple(1,3)
    g.splice(s,f)
    vt,s,_=g.triple(0,2)
    g.label("E0",[a[0],t[0][0]],[b[0],v0[0]])
    g.label("E1",[a[1],u1[0]],[b[1],v1[0]])
    g.label("E2",[a[2],u2[0]],[b[2],v2[0]])
    g.label("F",[a[3],b[3]],[t[0][1],vt[0]])
    g.label("L",[t[1][0],t[2][0]],[t[1][1],t[2][1]])
    for i,(x,y) in enumerate(((v0,vt),(u1,v1),(u2,v2))):
        g.label("A"+str(i),[x[1],y[1]],[x[2],y[2]])
    if seed:
        socket=g.splice(socket,g.seed())
    for _ in range(extra):
        x=[g.add(0) for i in range(4)]
        y=[g.add(1) for i in range(4)]
        for i,j in product(range(4),repeat=2):
            if i!=j:g.connect(x[i],y[j])
        socket=g.splice(socket,edge(x[0],y[1]))
    g.E=sorted(g.E)
    return g

def adjacency(n,E):
    G=[set() for i in range(n)]
    for u,v in E:
        assert 0<=u<v<n and v not in G[u]
        G[u].add(v);G[v].add(u)
    return G

def parts(G,S):
    todo=set(S)
    while todo:
        Q=[min(todo)]
        todo.remove(Q[0])
        for u in Q:
            for v in sorted(G[u]&todo):
                todo.remove(v);Q.append(v)
        yield Q

def rank(A):
    B={}
    for a in A:
        while a:
            i=a.bit_length()
            if i not in B:
                B[i]=a
                break
            a^=B[i]
    return len(B)

def check(g):
    p,E=g.p,g.E
    G=adjacency(len(p),E)
    M=[(u,v) for u,v in E if p[u]==p[v]]
    assert M==sorted(g.z.values())
    D={v for e in M for v in e}
    assert all(len(N)==3 and not any(G[u]&N for u in N) for N in G)
    assert len(D)==2*len(M) and all(len(G[u]&D)==1 for u in D)
    assert all(len(G[u]&D)<=1 for u in set(range(len(G)))-D)
    H=list(parts(G,set(range(len(G)))-D))
    assert len(H)==6
    for K in [list(range(len(G)))]+H:
        assert all(len(list(parts(G,set(K)-{v})))==1 for v in K)
    pid={v:i for i,K in enumerate(H) for v in K}
    A={}
    for key,(u,v) in g.z.items():
        a=0
        for x in (G[u]|G[v])-D:
            a^=1<<pid[x]
        A[key]=a
    print("n",len(p),"m",len(E),"uncut",len(M),"p sum",sum(p),"sizes",list(map(len,H)))
    print("columns",A,"rank",rank(A.values()))
    expect={"E0":15,"E1":27,"E2":23,"F":39}
    assert {k:v for k,v in A.items() if v}==expect
    assert sum(p)%2==1 and rank(A.values())==4
    assert all((a&3) in (0,3) for a in A.values())
    for i in range(len(G)):
        r=p.copy()
        r[i]^=1
        count,_=solve(E,r)
        assert count==marked_count(E,r)==0,(i,count)
    print("one-exception tests",len(p),"all impossible")
    return G,H,D

if __name__=='__main__':
    check(graph())

