"""Counterexample families. All internal vertex lists start at zero."""
from blocks import *

Z=[(0,4),(0,5),(1,6),(1,7),(2,4),(2,6),(3,5),(3,7),(4,8),(5,9),(6,9),(7,8),(8,9)]
T=[(0,1),(0,2),(1,3),(2,4),(2,5),(3,4),(3,5)]

def short(r):
    require(r>=1)
    # Z on 0..9. W on 10..21. T on 22..27. Then 2r copies of C.
    E=Z+[(0,10),(1,11),(2,22),(3,23)]
    E.extend((u+10,v+10) for u,v in atom('W')[1])
    E.extend((u+22,v+22) for u,v in T)
    n=28
    last=26
    for i in range(2*r):
        E.append((last,n))
        E.extend((u+n,v+n) for u,v in atom('C')[1])
        last=n+1
        n+=14
    E.append((last,27))
    return n,norm(E)

def fblock():
    n,e=graph6(CODES['C'])
    def shift(E,k):return [(u+k,v+k) for u,v in E]
    # Form C-C with the two free ports renumbered 0 and 1.
    f=e+shift(e,n)+[(1,n)]
    def ren(x):
        return 1 if x==n+1 else n+1 if x==1 else x
    f=norm((ren(u),ren(v)) for u,v in f)
    # X(Q) has new terminals 0 and 1. The other two square
    # vertices 2,3 are joined to the old terminals 4,5.
    def X(F):
        return shift(F,4)+[(0,2),(0,3),(1,2),(1,3),(2,4),(3,5)]
    def D(F):
        return shift(F,2)+[(0,1),(0,2),(1,3)]
    return 2*n+10,norm(X(D(X(f))))

def atom(t):
    return fblock() if t=='F' else graph6(CODES[t])

def ring(j):
    require(j>=0)
    names='FBP'+'BP'*j+'B'
    n=0
    E=[]
    last=None
    for t in names:
        h,e=atom(t)
        if n:E.append((last,n))
        E.extend((u+n,v+n) for u,v in e)
        last=n+1
        n+=h
    E.append((last,0))
    return n,norm(E)

def cap():
    E=[]
    n=2
    for word in ('ABA','ABC'):
        w=0
        for t in word:
            m,e=atom(t)
            E.append((w,n))
            E.extend((u+n,v+n) for u,v in e)
            w=n+1;n+=m
        E.append((w,1))
    return n,norm(E)

def many(counts):
    """For each i, run a chain from y(K_i) to y(J_{i+1}), cyclically."""
    h=len(counts)
    require(h>=1 and min(counts)>=1)
    s,e=cap()
    E=[]
    for i in range(2*h):
        E.extend((u+i*s,v+i*s) for u,v in e)
    n=2*h*s
    for i,k in enumerate(counts):
        E.append((2*i*s,(2*i+1)*s))
        a=2*i*s+1
        b=(2*((i+1)%h)+1)*s+1
        for _ in range(k):
            m,f=atom('P')
            E.append((a,n))
            E.extend((u+n,v+n) for u,v in f)
            a=n+1;n+=m
        E.append((a,b))
    return n,norm(E)

def longring(k):
    return many([k])

def edgelist(n,e):
    return str(n)+'\n'+''.join(f'{a} {b}\n' for a,b in e)

if __name__=='__main__':
    from argparse import ArgumentParser
    parser=ArgumentParser()
    parser.add_argument('family',choices=['short','square','girth5','many'])
    parser.add_argument('index',type=int,nargs='+')
    opt=parser.parse_args()
    if opt.family=='many':
        G=many(opt.index)
    else:
        require(len(opt.index)==1)
        G=dict(short=short,square=ring,girth5=longring)[opt.family](opt.index[0])
    print(edgelist(*G),end='')
