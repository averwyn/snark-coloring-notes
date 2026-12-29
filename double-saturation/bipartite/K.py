"""Finite signed six-contact calculation for K.md."""
from itertools import product
from fractions import Fraction

SIGNS=(1,-1)
def allowed(a,b):
    p,q,l=a
    d,e,z=b
    return p!=q or (d==e==-p) or (d==-e and z==d)


def states():
    for a in product(SIGNS,repeat=3):
        if a[0]!=1:
            continue
        for cube in product((1,-1,0),repeat=3):
            d,e,z=cube
            outcomes=[b for b in product(SIGNS,repeat=3)
                      if all(x==0 or x==y for x,y in zip(cube,b))]
            if not all(allowed(a,b) for b in outcomes):
                continue
            if d==e==0:
                continue
            if d==e and any(d==-b[2] for b in outcomes):
                continue
            yield a,cube


def monomial(a,b,m):
    value=1
    for x,y in zip(a+b,m):
        if y:
            value*=x
    return value


def system():
    bag=list(states())
    for m in product((0,1),repeat=6):
        if sum(m)%2:
            continue
        power=(sum(m[:3])-sum(m[3:]))//2
        factor=Fraction(-1,3)**power
        yield ([factor*monomial(a,b,m) for a,b in bag]+
               [-monomial(b,a,m) for a,b in bag])


def bad(a,b):
    p,q,l=a
    d,e,z=b
    return p==q and (l,d,e,z) not in [(-p,-p,-p,-p),(-p,0,-p,p)]


COEFF=[0,0,11,-11,-4,8,5,-1,-4,8,5,-1,0,0,11,-11,
       -4,8,5,-1,30,-10,1,19,-30,10,-23,3,12,-24,-15,3]


def verify():
    bag=list(states())
    n=len(bag)
    rows=list(system())
    assert len(rows)==len(COEFF)==32
    values=[sum(c*row[j] for c,row in zip(COEFF,rows))
            for j in range(2*n)]
    assert all(x<=0 for x in values)
    excluded=[j for j,(a,b) in enumerate(bag) if bad(a,b)]
    assert all(values[j]<=-48 for j in excluded)
    print('columns per orientation',n,'forward bad columns',len(excluded))
    print('maximum weighted column',max(values),
          'maximum bad weighted column',max(values[j] for j in excluded))


if __name__=='__main__':
    verify()


