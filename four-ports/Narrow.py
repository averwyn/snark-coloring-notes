# SPDX-License-Identifier: MIT
"""Local inclusions improving the restrictions for two and three positions."""
from itertools import product
from Bridge import outside,allcodes

if not __debug__:
    raise RuntimeError("Run without -O")

def enlarged(kind,name):
    return {q+(j,) for b in (0,1) for q,h,_ in outside(kind,name,b)
            for j in allcodes(b,h)}

def adjacent(exceptions):
    out=set()
    for i,j in product(range(6),repeat=2):
        for a,b,e in product(range(2),repeat=3):
            x=i//3+a+e
            y=j//3+b+e
            if x==y or x==i//3+i%3 or y==j//3+j%3:continue
            if (2*a+x,2*b+y) not in exceptions:out.add((i,j))
    return out

def check():
    for kind in ['M','R']:
        e=enlarged(kind,'E')
        o=enlarged(kind,'O')
        assert e<=o
        print('three positions',kind,'E into O',len(e),len(o))
    for i in '01':
        r=enlarged('R','B'+i)
        assert r==enlarged('R','A'+i)
        print('repeated labels, shared contact',i,'both lists',len(r))
    a=adjacent({(1,1),(4,4)})
    b=adjacent({(0,0),(5,5)})
    assert len(a)==34 and a==b
    print('two positions, adjacent exterior vertices, both lists',len(a))
    print('all strengthened inclusions passed')

if __name__=='__main__':check()

