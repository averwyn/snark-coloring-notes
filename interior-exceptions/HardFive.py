# SPDX-License-Identifier: MIT
"""Check the obstruction to using only ordinary labels at a maximum cut."""
from itertools import combinations, product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run without -O or -OO to enable assertions.")

def edge(x,y):
    assert x!=y
    return (x,y) if x<y else (y,x)

NEIGHBORS=((1,3),(1,4),(2,3),(2,4),(0,1,2),(0,3,4))
BLOCK=sorted((i,5+j) for j,N in enumerate(NEIGHBORS) for i in N)
PORTS=(0,5,6,7,8)
BITS=(0,1)

def make(r):
    assert r in (4,8)
    p=([0]*5+[1]*6)*r
    E={(11*i+x,11*i+y) for x,y in BLOCK for i in range(r)}
    labels=[]
    def add(A,B):
        u=len(p)
        labels.append((u,A,B))
        a=1-p[A[0]]
        assert len(A)==len(B)==2 and all(p[v]!=a for v in A+B)
        p.extend([a,a])
        E.add((u,u+1))
        E.update((z,u) for z in A)
        E.update((z,u+1) for z in B)
    def pair(i):
        return (11*i+5,11*i+8)
    def split(i,j,L=(6,7),R=(6,7)):
        add((11*i+L[0],11*j+R[0]),(11*i+L[1],11*j+R[1]))
    add((0,11),(22,33))
    add(pair(0),pair(1))
    add(pair(2),pair(3))
    if r==4:
        split(0,2)
        split(1,3)
    else:
        for i in range(4):split(i,i+4,(6,7),(5,8))
        split(4,5)
        split(6,7)
        add((44,66),(55,77))
    return p,sorted(E),labels

def graph(p,E):
    g=[set() for v in p]
    for u,v in E:
        assert u<v and u not in g[v]
        g[u].add(v)
        g[v].add(u)
    assert all(len(S)==3 for S in g)
    return g

def inspect(p,E):
    g=graph(p,E)
    M=[(x,y) for x,y in E if p[x]==p[y]]
    D={i for e in M for i in e}
    assert len(D)==2*len(M) and all(len(a&D)<=1 for a in g)
    girth=len(p)+1
    for x,y in E:
        Q=[x]
        d={x:0}
        for u in Q:
            for v in g[u]:
                if v not in d and (u,v)!=(x,y):
                    d[v]=d[u]+1
                    Q.append(v)
        assert len(Q)==len(g)
        girth=min(girth,1+d[y])
    assert girth>=5
    return len(M),girth

def tait(p,E):
    graph(p,E)
    edges=[[] for i in p]
    for i,(u,v) in enumerate(E):
        edges[u].append(i)
        edges[v].append(i)
    adj=[tuple((set(edges[u])|set(edges[v]))-{i}) for i,(u,v) in enumerate(E)]
    def rec(color,queue):
        for i in queue:
            b=color[i]
            assert b in (1,2,4)
            for j in adj[i]:
                if not (color[j]&b):continue
                color[j]^=b
                if color[j]==0:return None
                if color[j] in (1,2,4):queue.append(j)
        i=next((i for i,b in enumerate(color) if b in (3,5,6)),None)
        if i is None:i=next((i for i,b in enumerate(color) if b==7),None)
        if i is None:return [b.bit_length()-1 for b in color]
        for z in (1,2,4):
            if z&color[i]:
                d=color[:]
                d[i]=z
                r=rec(d,[i])
                if r:return r
        return None
    start=[7]*len(E)
    for i,c in zip(edges[0],(1,2,4)):start[i]=c
    result=rec(start,edges[0][:])
    if result:assert all({result[i] for i in A}=={0,1,2} for A in edges)
    return result

def check(p,E,bits):
    assert len(E)==len(bits) and set(bits)<=set(BITS)
    s=[0]*len(p)
    for (u,v),b in zip(E,bits):
        s[u]+=b
        s[v]+=b
    assert all(s[u]!=s[v] for u,v in E)
    changed={i for i,d in enumerate(s) if p[i]!=d%2}
    D={i for x,y in E if p[x]==p[y] for i in (x,y)}
    assert not changed-D
    return sorted(changed)

def prescribed(p,E):
    # Exact parity oracle over GF(2).
    inc=[[] for v in p]
    for j,(x,y) in enumerate(E):
        inc[x].append(j)
        inc[y].append(j)
    rows={}
    def add(I,rhs):
        t=sum(2 << j for j in I)+rhs
        while t>1:
            h=t.bit_length()-1
            if h not in rows:
                rows[h]=t
                return True
            t^=rows[h]
        return not t
    for x,L in enumerate(inc):
        if not add(L,p[x]):return None
    for j,(x,y) in enumerate(E):
        if p[x]!=p[y]: continue
        if not add([j],p[x]):return None
        if not add([next(i for i in inc[u] if i!=j) for u in (x,y)],1):return None
    solution=1
    for h in sorted(rows):
        if (rows[h]&solution).bit_count()%2:
            solution|=1<<h
    return [(solution>>(i+1))&1 for i in range(len(E))]

def witness(p,E,labels):
    for k in range(len(labels)+1):
        if (sum(p)+k)%2:continue
        for L in combinations(labels,k):
            for choice in product(BITS,repeat=k):
                q=p[:]
                for (u,_,_),c in zip(L,choice):q[u+c]^=1
                w=prescribed(q,E)
                if w:
                    assert len(check(p,E,w))==k
                    return w
    raise AssertionError("no weighting preserving all contact parities")

def local():
    # Ordinary port bits prescribe the unique forbidden terminal sums.
    counts={}
    for b in product(BITS,repeat=5):
        forbidden=[1+2*b[0]]+[2*j for j in b[1:]]
        cnt=0
        for h in product(BITS,repeat=14):
            s=[0]*11
            for v,d in zip(PORTS,b):s[v]=d
            for (x,y),d in zip(BLOCK,h):
                s[x]+=d
                s[y]+=d
            if any(s[v]==d for v,d in zip(PORTS,forbidden)):continue
            if all(s[x]!=s[y] for x,y in BLOCK):cnt+=1
        counts[b]=cnt
    failed=[b for b in counts if not counts[b]]
    assert set(failed)=={b for b in counts if b[0]==0 and sum(b[1:])==3}
    print("local lists",len(counts),"impossible",len(failed))
    return counts

def ordinary(p,labels,counts):
    for choices in product(BITS,repeat=len(labels)):
        incoming={}
        for flip,(u,A,B) in zip(choices,labels):
            for j,pair in enumerate((A,B)):
                for v in pair:
                    assert v not in incoming and p[v]!=p[u]
                    incoming[v]=flip^j
        assert any(counts[tuple(incoming[11*i+j] for j in PORTS)]==0
                   for i in range(4))
    print("ordinary assignments rejected by first four rows", 2**len(labels))

def cut_minima(r,p,E,labels):
    records=[]
    for z in product(BITS,repeat=r-1):
        flips=(0,)+z
        cost=0
        choices=[]
        for u,A,B in labels:
            a=sum(flips[v//11] for v in A)
            b=sum(flips[v//11] for v in B)
            losses=[(a if not x else 2-a)+(b if not y else 2-b)+(x==y)
                    for x,y in product(BITS,repeat=2)]
            cost+=min(losses)
            choices.append([a for a,d in zip(product(BITS,repeat=2),losses)
                            if d==min(losses)])
        records.append((cost,choices,flips))
    m=min(t[0] for t in records)
    total=induced=0
    for cost,choices,flips in records:
        if cost!=m:continue
        for signs in product(*choices):
            q=[p[i]^flips[i//11] for i in range(11*r)]
            for (u,A,B),(a,b) in zip(labels,signs):
                assert u==len(q)
                q.extend([p[u]^a,p[u+1]^b])
            M={(u,v) for u,v in E if q[u]==q[v]}
            assert len(M)==m
            D={x for e in M for x in e}
            total+=1
            if len(D)==2*m and sum(x in D and y in D for x,y in E)==m:
                if r==8:assert p==q
                induced+=1
    return m,total,induced

def boundary_cuts():
    # Enumerate every nonconstant internal partition.
    # The star of a contact is the only possible two-cut of the intact block.
    for omit in (None,(1,9)):
        for flip in product(BITS,repeat=10):
            q=(0,)+flip
            if not any(q):continue
            loss=sum(q[x]!=q[y] for x,y in BLOCK if (x,y)!=omit)
            assert loss>=2
            if omit is None and loss==2:
                a=sum(q)
                assert min(a,11-a)==1
                assert q.index(int(a==1)) in PORTS
    print("intact and opened block cut tests passed")

def petersen():
    V=list(combinations(range(4),2))
    E={(i,j) for i,j in combinations(range(6),2) if not set(V[i]) & set(V[j])}
    for i in range(4):
        E.update((j,6+i) for j,t in enumerate(V) if i in t)
    P=[0]*6+[1]*4
    assert min(sum(q[i]==q[j] for i,j in E) for q in product(BITS,repeat=10))==3
    assert not tait(P,sorted(E))
    return V

def all_five(p,E,w):
    # Verify every induced maximum cut, normalized by keeping the first
    # core vertex on side zero. The sign of point 0 is fixed by splicing.
    e=(45,53)
    f=(8,13)
    full,R,ex=add_snark(p,E,w)
    F=sorted([f]+[(i-108,j-108) for i,j in R if i>=108])
    ints=[(i-6,j-6) for i,j in F if 6<=i<j<19 and (i,j)!=f]
    assert len(ints)==17
    for bits in product(BITS,repeat=12):
        if not any(bits):continue
        q=(0,)+bits
        assert sum(q[x]!=q[y] for x,y in ints)>=2
    certificates=[]
    for signs in product(BITS,repeat=10):
        if signs[6]!=1:continue
        q=list(signs[:6])
        for b in signs[6:]:
            q.extend([b]*7+[1-b]*6)
        if sum(q[i]==q[j] for i,j in F)!=3:continue
        W=prescribed(q,F)
        assert W and not check(q,F,W)
        orig=dict(zip(E,w))
        t=W[F.index(f)]
        if orig[e]!=t:
            path=(45,50,48,52,46,53,45)
            for x,y in zip(path,path[1:]):orig[edge(x,y)]^=1
        assert orig.pop(e)==t
        orig.update({(i+108,j+108):z for (i,j),z in zip(F,W) if (i,j)!=f})
        orig[e[0],108+f[0]]=t
        orig[e[1],108+f[1]]=t
        assert sorted(orig)==R
        witness=[orig[a] for a in R]
        for inv in BITS:
            cut=[x^inv for x in p+q]
            assert inspect(cut,R)==(13,6)
            assert check(cut,R,[x^inv for x in witness])==[91,94,96,98]
        certificates.append(''.join(map(str,signs))+' '+''.join(map(str,witness)))
    assert len(certificates)==5
    return certificates

def add_snark(p,E,w):
    # Cage on 13 vertices: remove the line {0,1,3} from the Heawood graph.
    # The other six lines have indices 7,...,12.
    V=petersen()
    q=[0]*6
    W={(i,j):0 for i,j in combinations(range(6),2) if not set(V[i]) & set(V[j])}
    for r in range(4):
        k=len(q)
        q.extend([1]*7+[0]*6)
        for j in range(1,7):
            for z in (0,1,3):
                W[k+(j+z)%7,k+j+6]=0
        for a,v in zip((0,1,3),[i for i,t in enumerate(V) if r in t]):
            W[v,k+a]=int(0 in V[v])
        # Complete the prescribed parities on a tree of the internal graph.
        par={k:None}
        queue=[k]
        for x in queue:
            for y in range(k,k+13):
                if y not in par and edge(x,y) in W:
                    par[y]=x
                    queue.append(y)
        assert len(queue)==13
        for x in reversed(queue[1:]):
            if q[x]!=sum(v for e,v in W.items() if x in e)%2:
                W[edge(x,par[x])]^=1
    f=(8,13)
    # The chosen edge is P_2--L_1. The following cycle permits a bit change.
    e=(45,53)
    orig=dict(zip(E,w))
    if W[f]!=orig[e]:
        x,y=f
        Q=[x]
        parent={x:None}
        for v in Q:
            for u in range(6,19):
                if u!=v and u not in parent and edge(v,u)!=f and edge(v,u) in W:
                    parent[u]=v
                    Q.append(u)
        assert y in parent
        W[f]^=1
        while y!=x:
            W[edge(y,parent[y])]^=1
            y=parent[y]
    Qedges=sorted(W)
    assert inspect(q,Qedges)==(3,6)
    assert not check(q,Qedges,[W[a] for a in Qedges])
    t=orig.pop(e)
    assert W.pop(f)==t
    offset=len(p)
    orig.update({(offset+x,offset+y):b for (x,y),b in W.items()})
    orig[e[0],offset+f[0]]=t
    orig[e[1],offset+f[1]]=t
    ordered=sorted(orig)
    return p+q,ordered,[orig[z] for z in ordered]

def certificate(p,E,w,save=False):
    filename=Path(__file__).with_name(f"Five{len(p)}.txt")
    data="# sides "+''.join(map(str,p))+"\n# u v bit\n"
    data+=''.join(f"{x} {y} {v}\n" for (x,y),v in zip(E,w))
    if save:filename.write_text(data,encoding="ascii")
    assert filename.read_text(encoding="ascii")==data
    return filename.name

def run():
    counts=local()
    boundary_cuts()
    for r in (4,8):
        p,E,L=make(r)
        ordinary(p,L,counts)
        cuts=cut_minima(r,p,E,L)
        assert cuts[:2]==((4,2) if r==4 else (10,27)) and (r==4 or cuts[2]==1)
        assert inspect(p,E)==(len(L),6)
        print("order",len(p),"uncut/girth",(len(L),6),"minimum and cuts",cuts)
        c=tait(p,E)
        assert c
        print("Tait word",''.join(map(str,c)))
        w=witness(p,E,L)
        print("deviations",check(p,E,w))
        print(certificate(p,E,w,"--write" in sys.argv))
    cert=all_five(p,E,w)
    filename=Path(__file__).with_name("FiveAll.txt")
    data="# Petersen sides and edge bits in Five166.txt order\n"+'\n'.join(cert)+'\n'
    if "--write" in sys.argv:filename.write_text(data,encoding="ascii")
    assert filename.read_text(encoding="ascii")==data
    print("all induced maximum cuts, up to complement",len(cert))
    p,E,w=add_snark(p,E,w)
    assert len(p)==166 and inspect(p,E)==(13,6)
    print("snark order",len(p),"uncut/girth",inspect(p,E),"deviations",check(p,E,w))
    print(certificate(p,E,w,"--write" in sys.argv))

if __name__=="__main__":
    run()
