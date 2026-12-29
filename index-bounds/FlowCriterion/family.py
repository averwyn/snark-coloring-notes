# SPDX-License-Identifier: MIT
"""Generate the unbounded family. All graph vertices are numbered from zero."""


def base(t):
    """Petersen with t triangle insertions. Each oriented outdegree is 1 or 2."""
    assert t>=0
    arcs=[(i,(i+1)%5) for i in range(5)]
    arcs += [(i+5,5+(i+2)%5) for i in range(5)]
    arcs += [(i,i+5) for i in range(5)]
    n=10
    for _ in range(t):
        slots=[i for i,e in enumerate(arcs) if 0 in e]
        assert len(slots)==3
        for k,v in zip(slots,(0,n,n+1)):
            arcs[k]=tuple(v if q==0 else q for q in arcs[k])
        arcs.extend([(0,n),(n,n+1),(n+1,0)])
        n+=2
    return n,arcs


def build(t):
    n,arcs=base(t)
    graph=[]
    S=set()
    groups=[]
    cycles=[]
    cuts=[[] for _ in range(n)]
    def node():
        graph.append(set())
        return len(graph)-1
    def join(x,y):
        assert x!=y and y not in graph[x]
        graph[x].add(y)
        graph[y].add(x)

    for i in range(n):
        # The central tree is a path of order three.
        leaves=[node(),node(),node()]
        x,y,z=leaves
        join(x,y);join(y,z)
        def position(a,b):
            q=node()
            S.add(q)
            join(a,q);join(q,b)
            return q
        primary=[]
        layer=[]
        for root in (x,x,y,z,z):
            u=node()
            primary.append(position(root,u))
            layer.append(u)
        for _ in range(2):
            front=[]
            for u in layer:
                for _ in range(2):
                    v=node()
                    primary.append(position(u,v))
                    front.append(v)
            layer=front
        assert len(layer)==20
        sockets=[]
        rim=[]
        for j,v in enumerate(layer):
            rim.append(v)
            if j in (0,7,14):
                sockets.append(node())
                rim.append(sockets[-1])
        for a,b in zip(rim,rim[1:]+rim[:1]):
            primary.append(position(a,b))
        assert len(primary)==58
        outgoing=0
        for k,(a,b) in enumerate(arcs):
            if i not in (a,b):
                continue
            sock=sockets.pop()
            if a==i:
                q=node()
                join(sock,q)
                S.add(q)
                primary.append(q)
                outgoing+=1
                cuts[i].append((k,q))
            else:
                cuts[i].append((k,sock))
        assert not sockets and outgoing in (1,2)
        def pair(q):
            assert len(set(q))==4
            a,b=node(),node()
            join(a,b)
            for v in q[:2]:join(v,a)
            for v in q[2:]:join(v,b)
            return a,b
        # Force an odd cycle around the left leaf, using two of its positions.
        a,b=pair([primary[0],primary[2],primary[1],primary[3]])
        cycles.append([x,primary[0],a,b,primary[1]])
        primary=primary[4:]
        if outgoing==1:
            A=[node() for _ in range(3)]
            B=[node() for _ in range(3)]
            aux=[position(u,v) for u in A for v in B]
            for j in (0,3,6):
                pair(aux[j:j+3]+[primary.pop()])
        assert len(primary)%4==0
        for j in range(0,len(primary),4):pair(primary[j:j+4])
        groups.append((x,len(graph)))
        assert len(graph)-x==(149 if outgoing==1 else 131)
    for k,(u,v) in enumerate(arcs):
        a=dict(cuts[u])[k]
        b=dict(cuts[v])[k]
        assert a in S and b not in S
        join(a,b)
    assert len(graph)==140*n
    return graph,S,groups,cycles


def audit(graph,S,groups,cycles):
    """Check structural data, including cuts, odd cycles and bridgelessness."""
    n=len(graph)
    assert all(len(w)==3 and v not in w and all(v in graph[u] for u in w)
               for v,w in enumerate(graph))
    assert not any(graph[x]&graph[y] for x in range(n) for y in graph[x])
    assert all(not (graph[x]&S) for x in S)
    assert groups[0][0]==0 and groups[-1][1]==n
    assert all(p[1]==q[0] for p,q in zip(groups,groups[1:]))
    assert len(cycles)==len(groups)
    for (a,b),W in zip(groups,cycles):
        assert len(W)==len(set(W))==5 and all(a<=x<b for x in W)
        assert all(y in graph[x] for x,y in zip(W,W[1:]+W[:1]))
        assert sum(not a<=y<b for x in range(a,b) for y in graph[x])==3
    par=[-1]*n
    par[0]=0
    order=[0]
    for x in order:
        for y in graph[x]:
            if par[y]<0:
                par[y]=x
                order.append(y)
    assert len(order)==n
    # Fundamental cycles mark the tree edges on cycles.
    index={v:i for i,v in enumerate(order)}
    covered=set()
    for x in order:
        for y in graph[x]:
            if x>=y or x==par[y] or y==par[x]:continue
            a,b=x,y
            while a!=b:
                if index[a]<index[b]:a,b=b,a
                covered.add(a)
                a=par[a]
    assert len(covered)==n-1


def petersen_check():
    """Direct proper edge-coloring test, independent of the matching argument."""
    n,arcs=base(0)
    used=[set() for _ in range(n)]
    def solve(k):
        if k==len(arcs):return True
        a,b=arcs[k]
        for c in range(3 if k else 1):
            if c in used[a] or c in used[b]:continue
            used[a].add(c);used[b].add(c)
            if solve(k+1):return True
            used[a].remove(c);used[b].remove(c)
        return False
    assert not solve(0)
