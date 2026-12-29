"""Eight complete blocks with an obstructed first orientation."""
from itertools import product
from base import W,S,T,M,P,N
from Boundary import fano
from Verifier import topology,witness

def build(code,cross):
    # x=1,y=2,p=3,q=4,u=5,v=6; b=7,c=8; exterior square 9..12.
    g=[set() for _ in range(13)]
    saturation={0,7,8,11,12}
    def edge(i,j):
        assert i!=j and j not in g[i]
        g[i].add(j)
        g[j].add(i)
    for e in ((0,1),(0,2),(1,3),(1,4),(2,7),(2,8),(3,7),(4,8),
              (5,6),(6,8),(9,11),(9,12),(10,11),(10,12)):
        edge(*e)
    edge(5 if cross else 6,7)
    def part(which,targets,repair):
        rows=((7,1,3),)+fano()[1:]
        contacts=7,0,7
        if which=='positive':
            rows=fano()[1:]
            contacts=0,1,3
        elif which=='one':
            rows=()
            contacts=0,0,0
        elif which in ('distinct','twins'):
            rows+=((7,9,10),(8,9,10),(8,9,10))
            contacts=7,0,8
            if which=='twins':
                rows+=((7,11,12),(0,11,12))
                contacts=11,12,8
        n=len(rows)+1
        assert sorted(contacts)==sorted(i for i in range(n)
                                        for _ in range(3-sum(i in r for r in rows)))
        ordinary=[bits for bits in product((0,1),repeat=n)
                  if all(len({bits[i]for i in r})==2 for r in rows)]
        ratios={bits[contacts[0]]^bits[contacts[1]] for bits in ordinary}
        assert ratios=={int(which not in ('positive','one'))}
        off=len(g)
        g.extend(set() for _ in range(2*n-1))
        for i,triple in enumerate(rows):
            for j in triple:edge(off+n+i,off+j)
        for j,t in zip(contacts,targets):edge(off+j,t)
        saturation.update(range(off,off+n))
        if repair:
            # Change one triple avoiding every designated variable.
            t=next(i for i,r in enumerate(rows) if i>0 and i<=6
                   and not set(r).intersection((0,7,*contacts)))
            saturation.add(off+n+t)
            for j in rows[t]:saturation.remove(off+j)
        return ordinary,contacts
    f,fs=part(code,(5,6 if cross else 5,9),code!='positive')
    a,ws=part('repeat' if code=='positive' else 'one',(3,4,10),code=='positive')
    F={(bits[fs[0]],bits[fs[1]]) for bits in f}
    A={(bits[ws[0]],bits[ws[1]]) for bits in a}
    for (d,e),(l,r),b,c in product(F,A,(0,1),(0,1)):
        if (d+e+b+c)%2==0:continue
        w=l+r+b+c
        assert w%2==0
        if w!=2:assert b==c==w//4
    return [sorted(row) for row in g],saturation,len(f),len(a)
if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions.")
    checks=0
    for code,cross in product(('repeat','distinct','twins','positive'),(False,True)):
        g,sat,f,a=build(code,cross)
        topology(g)
        assert {i for i,row in enumerate(g) if len(row)==2}=={0,11,12}
        print(code,'crossed' if cross else 'parallel',len(g),'vertices, ordinary assignment counts',f,a)
        print('Adjacency',g)
        for l,r in product((P,N),repeat=2):
            indices=witness(g,sat,{11:l,12:r})
            print('PN'[int(l==N)]+'PN'[int(r==N)],indices)
            checks+=1
    print(checks,"full-word witnesses passed.")
