# SPDX-License-Identifier: MIT
"""A sufficient condition and construction of a locally irregular two-coloring.

Only nonempty simple cubic graphs are used. For an independent set S,
the components outside S must have odd tree order or be single edges.
The four neighbors in S for each edge must be distinct, and their four-sets
must be disjoint. See FlowCriterion.pdf for the proof and the exact test.
"""
from collections import deque


def parts(graph,S):
    assert graph and all(len(v)==3 for v in graph)
    assert all(not (set(graph[v])&S) for v in S)
    seen=set(S)
    trees=[]
    pairs=[]
    special=set()
    for r in range(len(graph)):
        if r in seen:continue
        bip={r:0}
        order=[r]
        links=[]
        seen.add(r)
        for v in order:
            for u in sorted(graph[v]):
                if u in S:
                    links.append((v,u));continue
                if u not in seen:
                    order.append(u)
                    seen.add(u)
                    bip[u]=1-bip[v]
                else:
                    assert bip[u]!=bip[v]
        assert len(links)==len(order)+2, "a component is not a tree"
        if len(order)==2:
            for _,u in links:
                assert u not in special
                special.add(u)
            pairs.append((bip,links))
        else:
            assert len(order)%2==1
            trees.append((bip,links))
    return trees,pairs,special


def flow_test(trees,S,special):
    """Route the fixed supply once, then test each additional nine independently."""
    R=len(trees)
    ids={s:R+i for i,s in enumerate(sorted(S))}
    sink=R+len(S)
    source=sink+1
    adj=[[] for _ in range(source+1)]
    head=[]
    cap=[]
    def arc(v,w,c):
        adj[v].append(len(head));head.append(w);cap.append(c)
        adj[w].append(len(head));head.append(v);cap.append(0)
    total=sum(8*(len(t)-1) for t,_ in trees)
    for i,(t,links) in enumerate(trees):
        arc(source,i,8*(len(t)-1))
        for _,s in links:
            arc(i,ids[s],total+10)
            arc(ids[s],i,4)
    for s in sorted(special):arc(ids[s],sink,1)
    def transfer(start,amount):
        while amount:
            pred=[-1]*len(adj)
            pred[start]=-2
            todo=deque([start])
            while todo and pred[sink]<0:
                v=todo.popleft()
                for a in adj[v]:
                    w=head[a]
                    if cap[a] and pred[w]==-1:
                        pred[w]=a
                        if w==sink:break
                        todo.append(w)
            if pred[sink]<0:return False
            d=amount
            w=sink
            route=[]
            while w!=start:
                a=pred[w]
                route.append(a)
                d=min(d,cap[a])
                w=head[a^1]
            for a in route:
                cap[a]-=d;cap[a^1]+=d
            amount-=d
        return True
    if not transfer(source,total):return False
    base=cap.copy()
    for i in range(R):
        cap=base.copy()
        if not transfer(i,9):return False
    return True


def quotient(trees,pairs):
    """Kernel of the direct sum of position differences modulo the pair rows."""
    library={}
    null=[]
    pos=[]
    def new(v,link):
        while v:
            i=v.bit_length()-1
            if i not in library:
                library[i]=(v,link)
                return
            r,t=library[i]
            v^=r
            link^=t
        assert link
        null.append(link)
    for _,lst in pairs:
        new(sum(1<<s for v,s in lst),0)
    count=0
    for _,lst in trees:
        cols=[]
        for v,s in lst[:-1]:
            new((1<<s)^(1<<lst[-1][1]),1<<count)
            cols.append(count)
            count+=1
        pos.append(cols)
    # A basis of the dual of the kernel indexes the bits of each mask.
    mask=[0]*count
    for j,dep in enumerate(null):
        while dep:
            i=dep.bit_length()-1
            dep^=1<<i
            mask[i]|=1<<j
    families=[]
    for cols in pos:
        w=[mask[i] for i in cols]
        final=0
        for x in w:final^=x
        w.append(final)
        families.append([(w[i]^w[j],i,j) for i in range(len(w)) for j in range(i)])
    return families,len(null)


def representatives(families,dimension):
    """Shortest augmenting paths for independent representatives of restricted forms."""
    chosen={}
    while len(chosen)<dimension:
        lib={}
        for i,(a,*_) in chosen.items():
            c=1<<i
            while a:
                p=a.bit_length()-1
                if p not in lib:break
                x,y=lib[p];a^=x;c^=y
            assert a
            lib[p]=(a,c)
        back={i:None for i in range(len(families)) if i not in chosen}
        todo=deque(back)
        found=None
        while todo and found is None:
            i=todo.popleft()
            for elt in families[i]:
                a=elt[0]
                c=0
                while a:
                    p=a.bit_length()-1
                    if p not in lib:break
                    x,y=lib[p];a^=x;c^=y
                if a:
                    found=(i,elt);break
                while c:
                    j=c.bit_length()-1
                    c^=1<<j
                    if j not in back:
                        back[j]=(i,elt)
                        todo.append(j)
        assert found is not None
        while found is not None:
            i,elt=found
            chosen[i]=elt
            found=back[i]
    return [chosen.get(i,w[0])[1:] for i,w in enumerate(families)]


def color(graph,S,*,test=True):
    trees,pairs,special=parts(graph,S)
    if test and not flow_test(trees,S,special):return None
    families,k=quotient(trees,pairs)
    choice=representatives(families,k)
    equations={}
    def impose(a,d):
        while a:
            p=a.bit_length()-1
            if p not in equations:
                equations[p]=a,d
                return
            u,z=equations[p]
            a^=u;d^=z
        raise AssertionError('the selected rows should be independent')
    for bip,lst in pairs:
        impose(sum(1<<s for _,s in lst),1^(sum(bip[v] for v,_ in lst)%2))
    for (bip,lst),(i,j) in zip(trees,choice):
        def diff(x,y,value):
            a,b=lst[x];c,d=lst[y]
            impose((1<<b)^(1<<d),value^bip[a]^bip[c])
        diff(i,j,1)
        rest=[z for z in range(len(lst)) if z!=i and z!=j]
        for z in rest[1:]:diff(rest[0],z,0)
    assignment=0
    for p in sorted(equations):
        a,d=equations[p]
        if (assignment&a).bit_count()%2!=d:assignment|=1<<p
    weights={}
    for bip,lst in trees+pairs:
        bits=[]
        for v,s in lst:
            b=(assignment>>s)&1
            weights[tuple(sorted((v,s)))]=b
            bits.append(b^bip[v])
        assert sum(bits) in (1,len(bits)-1)
        shift=int(sum(bits)>1)
        root=lst[bits.index(1-shift)][0]
        seen={root}
        order=[root]
        for x in order:
            for v in graph[x]:
                if v not in S and v not in seen:
                    order.append(v);seen.add(v)
                    weights[tuple(sorted((x,v)))]=bip[x]^shift
        assert len(seen)==len(bip)
    return weights


def validate(graph,S,weights):
    assert len(weights)*2==3*len(graph) and set(weights.values())=={0,1}
    sums=[sum(weights[min(v,w),max(v,w)] for w in ns) for v,ns in enumerate(graph)]
    assert {v for v,d in enumerate(sums) if d in (0,3)}==S
    assert all(sums[v]!=sums[w] for v,w in weights)
    return tuple(sums.count(d) for d in range(4))
