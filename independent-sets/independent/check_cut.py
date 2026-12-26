"""Checks for the cut construction. Pure Python, deterministic."""
from itertools import product
from random import Random
from collections import Counter
from certificate import graph
from independent import require, pieces
from cut import construct


def link(a,u,v):
    require(v!=u and u not in a[v])
    a[u].add(v)
    a[v].add(u)


def verify(a,p):
    result=construct(a,p)
    require(result is not None)
    S,bits,u=result
    require(not any(a[v]&S for v in S))
    ps=pieces(a,S)
    require(ps is not None)
    for t in ps:
        k=sum(bits[min(s,v),max(s,v)]^t.side[v] for s,v in t.links)
        require(min(k,len(t.links)-k)==int(not t.cycle))
    return u


def cycle(a,j,l):
    for i in range(l):link(a,j+i,j+(i+1)%l)


def attach(a,p,group):
    for x,y,z,t in group:
        require(len({p[v] for v in (x,y,z,t)})==1)
        i=len(a)
        a.extend([set(),set()])
        p.extend([1-p[x]]*2)
        link(a,i,i+1)
        for v in (x,y):link(a,i,v)
        for v in (z,t):link(a,i+1,v)


def random_contacts(rng,bridge):
    if bridge:
        a=[set() for _ in range(18)]
        p=[i%2 for i in range(12)]+[1,0,1,0,1,0]
        cycle(a,0,6)
        cycle(a,6,6)
        path=[0,12,13,14,15,16,17,7]
        for x,y in zip(path,path[1:]):link(a,x,y)
        sides=[set(range(6))|set(path[1:j]) for j in range(1,8)]
    else:
        a=[set() for _ in range(16)]
        p=[i%2 for i in range(16)]
        cycle(a,0,16)
        # Replace one cycle edge by a two-terminal K3,3 minus one edge.
        a[0].remove(1)
        a[1].remove(0)
        a.extend(set() for _ in range(6))
        p.extend([1,1,1,0,0,0])
        for x in range(16,19):
            for y in range(19,22):
                if (x,y)!=(16,19):link(a,x,y)
        link(a,0,16)
        link(a,1,19)
        sides=[]
    group=[]
    for bit in (0,1):
        r=[v for v in range(len(a)) if len(a[v])==2 and p[v]==bit]
        require(len(r)==8)
        rng.shuffle(r)
        group.extend((r[:4],r[4:]))
    ee=sum(all(len(A.intersection(Q))%2==0 for Q in group) for A in sides)
    attach(a,p,group)
    require(sum(p)%2==1)
    return a,p,ee


def expand(g,p):
    a=[];bits=[];terminal={}
    for i,nb in enumerate(g):
        v=len(a)
        if any(p[i]==p[j] for j in nb):
            a.extend(set() for _ in range(5))
            bits.extend([p[i]]*3+[1-p[i]]*2)
            for x,j in enumerate(sorted(nb)):
                terminal[i,j]=v+x
                for y in (3,4):link(a,v+x,v+y)
        else:
            a.append(set());bits.append(p[i])
            for j in nb:terminal[i,j]=v
    for i,nb in enumerate(g):
        for j in nb:
            if i<j:link(a,terminal[i,j],terminal[j,i])
    return a,bits


if __name__=='__main__':
    rng=Random(285823)
    for bridge in (False,True):
        passed=Counter()
        for rep in range(500):
            a,p,ee=random_contacts(rng,bridge)
            if not ee:
                require(verify(a,p) is not None)
                passed['covered']+=1
            else:
                passed['outside_no_even_bridge_test']+=1
                if construct(a,p) is not None:
                    verify(a,p)
                    passed['also_passed']+=1
        print('Two cycles joined by a path' if bridge else 'One cycle with two-terminal insert',dict(passed))
        require(passed['covered']>0)
    g=[set() for _ in range(10)]
    cycle(g,0,5)
    for i in range(5):
        link(g,i,5+i)
        link(g,5+i,5+(i+2)%5)
    choices=list(product(range(2),repeat=10))
    loss=lambda p:sum(p[i]==p[j] for i in range(len(g)) for j in g[i] if i<j)
    best=min(map(loss,choices))
    require(best==3)
    count=0
    for p in choices:
        if loss(p)==best:
            verify(g,p)
            verify(*expand(g,p))
            count+=1
    print('Petersen and its terminal expansions, all oriented maximum cuts',count)
    print('Every reported witness has the required component and link counts.')
