# SPDX-License-Identifier: MIT
"""Construct and verify the ring family, in ordinary Python."""
from itertools import product
from pathlib import Path
from Affine import solve, marked_count, sums
import sys

if not __debug__:
    raise RuntimeError("Run without -O.")

def edge(x,y):
    assert x!=y
    return (x,y) if x<y else (y,x)

def graph(V,E):
    g={i:set() for i in V}
    for x,y in E:
        assert x<y and y not in g[x]
        g[x].add(y)
        g[y].add(x)
    return g

def conn(g,removed=()):
    s=set(g)-set(removed)
    assert s
    q=[min(s)]
    s.remove(q[0])
    for u in q:
        for v in g[u]&s:
            s.remove(v)
            q.append(v)
    return not s

def basic(V,E):
    g=graph(V,E)
    assert conn(g)
    for x,y in E:
        assert not g[x]&g[y]
        g[x].remove(y)
        g[y].remove(x)
        assert conn(g)
        g[x].add(y)
        g[y].add(x)

def skeleton():
    # Four vertices of a Petersen independent set, then six terminals.
    pairs=((0,1),(2,3),(0,2),(1,3),(0,3),(1,2))
    return pairs,sorted([(4+i,5+i) for i in (0,2,4)]+[(a,4+i) for i,p in enumerate(pairs) for a in p])

def cuts():
    _,E=skeleton()
    basic(range(10),E)
    seen=[]
    for p in product((0,1),repeat=10):
        b=sum(p[x]==p[y] for x,y in E)
        assert b>=3
        if b==3 and p[0]:seen.append(p)
    assert len(seen)==5
    def tait(i,used):
        if i==len(E):return 1
        a,b=E[i]
        ans=0
        for t in (1,2,4):
            if not (used[a]|used[b])&t:
                used[a]|=t
                used[b]|=t
                ans+=tait(i+1,used)
                used[a]^=t
                used[b]^=t
        return ans
    assert tait(0,[0]*10)==0
    return sorted(seen,reverse=True)

def seed(p):
    # Four punctured cubes. Each uses Y=0,1,2,3 (the ports are 1,2,3).
    pairs,_=skeleton()
    sides=[]
    E=set()
    for k,c in enumerate(p[:4]):
        sides += [c]*4+[1-c]*3
        E.update((7*k+j,7*k+3+i) for i in range(1,4) for j in range(4) if j!=i)
    sides+=list(p[4:])
    for i,pair in enumerate(pairs):
        E.update((7*k+1+i//2,28+i) for k in pair)
    E.update((28+i,29+i) for i in (0,2,4))
    return sides,sorted(E)

R=tuple(i for i in range(20) if i not in (0,3))
CELL={edge(i+10,(i+j)%10) for i in range(10) for j in range(3) if (i+j)%10 in R}
PORTS=((12,18),(11,10),(13,19))
OPEN=(5,14)
SOCKET=(0,4)
PATHS=((12,4,14,6,16,8,18),(11,1,10),(13,5,15,7,17,9,19))

def local():
    basic(R,CELL)
    H=graph(R,CELL-{OPEN})
    used=set()
    for path,ports in zip(PATHS,PORTS):
        assert (path[0],path[-1])==ports and not used.intersection(path)
        assert all(y in H[x] for x,y in zip(path,path[1:]))
        used.update(path)
    for rem in [(),(18,),(10,),(18,10),(16,6,7,8),(16,6,7,8,10),(18,12,2,4)]:
        assert conn(H,rem)
    print("Cell paths and 7 deletion tests passed")
    for i,p in enumerate(cuts()):
        sides,E=seed(p)
        assert len(sides)==34 and sum(sides)%2==0
        assert sum(sides[u]==sides[v] for u,v in E)==3
        if not i:
            basic(range(34),E)
            basic(range(7),[(u,v) for u,v in E if v<7 and (u,v)!=SOCKET])
        count,word=solve(E,sides)
        assert count==marked_count(E,sides) and count>0
        print("seed",i,"Petersen sides",''.join(map(str,p)),"weightings",count,"one witness",''.join(map(str,word)))
def assemble(m,p):
    assert m>=1
    sides,E=seed(p)
    E=set(E)-{SOCKET}
    nodes=[]
    for i in range(2*m):
        a={j:len(sides)+k for k,j in enumerate(R)}
        nodes.append(a)
        sides.extend(int(v>=10) for v in R)
        E.update(edge(a[x],a[y]) for x,y in CELL if i or (x,y)!=OPEN)
    E.update([(0,nodes[0][5]),(4,nodes[0][14])])
    for j in range(m):
        for k,(u,v) in enumerate(PORTS):
            a,b=(nodes[2*j],nodes[2*j+1]) if k!=2 else (nodes[2*j+1],nodes[(2*j+2)%(2*m)])
            t=len(sides)
            sides.extend((0,0))
            E.add((t,t+1))
            for block in (a,b):
                E.update([(block[u],t),(block[v],t+1)])
    return sides,sorted(E),nodes

def roles(m,t,c):
    # States of a pair of cells. D pays one terminal and one contact.
    assert 0<=c<=t and t+c<=2*m
    k=t-c
    r=['D']*c+['T']*(k//2)+['S']*(k%2)
    return r+['I']*(m-len(r))

def construct(m,p,t,c,E,g,nodes,r):
    # Follow the actual instructions of Section 5, independently of the
    # affine solve on the assembled graph. Use one exact seed weighting.
    sides,F=seed(p)
    _,seed_bits=solve(F,sides)
    fixed=dict(zip(F,seed_bits))
    socket_bit=fixed.pop(SOCKET)
    fixed[0,nodes[0][5]]=fixed[4,nodes[0][14]]=socket_bit
    def put(x,y,b):
        assert y in g[x] and fixed.setdefault(edge(x,y),b)==b
    def star(a,k):
        x=a[k]
        for y in g[x]:
            put(x,y,0)
            for z in g[y]-{x}:put(y,z,1)
    def link(j,k,left,right,changed):
        u=34+36*m+6*j+2*k
        v=u+1
        put(u,v,int(changed is not None))
        for a in [left,right]:
            x,y=[a[f] for f in PORTS[k]]
            put(u,x,int(a is changed))
            put(v,y,1)
            if changed is not None:
                for z in g[y]-{v}:put(y,z,0)
    for j,role in enumerate(roles(m,t,c)):
        a,b=nodes[2*j:2*j+2]
        link(j,0,a,b,b if role in "DT" else None)
        link(j,1,a,b,a if role in "TS" else None)
        link(j,2,b,nodes[(2*j+2)%(2*m)],None)
        if role=="D":
            # At port 12 the edge to U is already zero. Only the two
            # internal neighbors receive the two extra ones each.
            for y in [a[2],a[4]]:
                put(a[12],y,0)
                for z in g[y]-{a[12]}:put(y,z,1)
        if role=="I":star(a,16)
        if role in "SI":star(b,16)
    # Set nontree edges to zero, then close the parity equations bottom up.
    rem=set(g)
    while rem:
        root=rem.pop()
        parent={}
        q=[root]
        for x in q:
            for y in sorted(g[x]):
                if edge(x,y) in fixed:continue
                if y in rem:
                    rem.remove(y)
                    q.append(y)
                    parent[y]=x
                elif parent.get(x)!=y and parent.get(y)!=x:put(x,y,0)
        for x in reversed(q):
            deficit=r[x]^(sum(fixed.get(edge(x,y),0) for y in g[x])%2)
            if x!=root:put(x,parent[x],deficit)
            else:assert not deficit
    assert set(fixed)==set(E)
    return [fixed[e] for e in E]

def witness(m,p,t,c):
    sides,E,nodes=assemble(m,p)
    assert len(sides)==42*m+34
    off=34+36*m
    z=set()
    for j,kind in enumerate(roles(m,t,c)):
        e=off+6*j
        a,b=nodes[2*j:2*j+2]
        if kind=='D':
            z.update([e+1,a[12]])
        elif kind=='T':
            z.update([e+1,e+3])
        elif kind=='S':
            z.update([e+3,b[16]])
        else:
            z.update([a[16],b[16]])
    r=[b^(i in z) for i,b in enumerate(sides)]
    num,w=solve(E,r)
    assert num and num==marked_count(E,r)
    g=graph(range(len(r)),E)
    D={i for i in g if any(sides[i]==sides[k] for k in g[i])}
    C={i for i in g if i not in D and g[i]&D}
    assert len(z)==2*m and (len(z&D),len(z&C),len(z-D-C))==(t,c,2*m-t-c)
    literal=construct(m,p,t,c,E,g,nodes,r)
    for bits in [literal,w]:
        vals=sums(len(r),E,bits)
        assert all(vals[i]%2==r[i] for i in g)
        assert all(vals[x]!=vals[y] for x,y in E)
    return sides,E,literal

def raw(sides,E,w):
    return ("# sides "+''.join(map(str,sides))+"\n# u v bit\n"+
            ''.join(f"{x} {y} {b}\n" for (x,y),b in zip(E,w)))

def baseline(m,p):
    sides,E,nodes=assemble(m,p)
    n=len(sides)
    assert sum(sides[x]==sides[y] for x,y in E)==3*m+3
    assert all(len(a)==3 for a in graph(range(n),E).values())
    assert solve(E,sides)[0]==0
    if m<=2:basic(range(n),E)
    # Each cell plus its optional seed has even total side sum.
    for j,node in enumerate(nodes):
        W=set(node.values()) | (set(range(34)) if j==0 else set())
        assert sum(sides[i] for i in W)%2==0
        leaving=[(x,y) for x,y in E if (x in W)!=(y in W)]
        assert len(leaving)==6 and all(x in W and y>=34+36*m for x,y in leaving)
        assert len({(y-34-36*m)//2 for x,y in leaving})==3
    # All 16 bit patterns on the four attachments, both label bits.
    for u0,u1,v0,v1,b in product((0,1),repeat=5):
        changed=(u0+u1+b)%2+(v0+v1+b)%2
        deviations=(u0==v0)+(u1==v1)
        if (u0+u1+b)!=(v0+v1+b):
            assert deviations<=changed

def main():
    local()
    allp=cuts()
    for m in (1,2,3,4,6):
        tests=0
        for p in allp:
            baseline(m,p)
            for t in range(2*m+1):
                for c in range(min(t,2*m-t)+1):
                    witness(m,p,t,c)
                    tests+=1
        assert tests==5*(m+1)**2
        print("order",42*m+34,"all cuts up to complement",5,"optimal triples per cut",(m+1)**2,"checks",tests)
    example=raw(*witness(3,allp[0],2,2))
    assert example==Path(__file__).with_name("Ring160.txt").read_text(encoding="ascii")
    print("Ring160.txt agrees with the generated (2,2,2) witness.")

if __name__=='__main__':
    if len(sys.argv)>1:
        m,q,t,c=map(int,sys.argv[1:])
        assert 0<=q<5
        sys.stdout.write(raw(*witness(m,cuts()[q],t,c)))
    else:
        main()
