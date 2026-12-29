# SPDX-License-Identifier: MIT
"""Local sign and mark checks for EvenDirected.md, Python 3.10+."""
from itertools import product
S = (-1,1)
MARKS = ('P','N')


def cost(tag,spin,majority):
    return int(tag is not None) * (1 + int((tag=='P') == (spin==majority)))


def path(lists,left=None,right=None):
    n = len(lists)
    for edges in product(S,repeat=n-1):
        inp = (0,)+edges
        out = edges+(0,)
        sums = [x+y+sum(z) for x,y,z in zip(inp,out,lists)]
        if any(abs(x)!=1 for x in sums) or any(x==y for x,y in zip(sums,sums[1:])):
            continue
        slack = 5-n-cost(left,lists[0][-1],sums[0])-cost(right,lists[-1][-1],sums[-1])
        if slack >= 0:
            yield edges,sums,slack


def branches():
    n = 0
    for g,d in product(S,repeat=2):
        assert any(path([(g,g),(-g,),(g,),(d,-d)]))
        n += 1
    for a,b,c in product(S,repeat=3):
        assert any(any(path([(a,t),(b,c)])) for t in S)
        n += 1
        for m in MARKS:
            assert any(any(path([(a,t),(b,z)],right=m)) for t,z in product(S,repeat=2))
            assert any(any(path([(a,b),(c,z)],right=m)) for z in S)
            n += 2
    for x,y,m,k in product(S,S,MARKS,MARKS):
        got = any(any(path([(x,a),(y,b)],left=m,right=k)) for a,b in product(S,repeat=2))
        assert got == ((m,k)!=('P','P') or x!=y)
        n += 1
    for c in S:
        assert any(links==(-c,) and sums[0]==-c and room==3
                   for links,sums,room in path([(-c,c),(c,c)]))
        n += 1
    for l,a,b in product(S,repeat=3):
        if a==b==l:
            u,t = l,l
        elif a==b==-l:
            u,t = 1,-1
        else:
            u,t = -l,-l
        assert any(path([(u,t),(l,),(a,b)]))
        n += 1
    return n


def singleton():
    # The sign of y is normalized to t. A signed singleton profile may
    # also exchange the near bit labels relative to t.
    n = 0
    for m,t in product(MARKS,S):
        minority3, majority3 = set(),set()
        for z,cls in product(S,('H','L')):
            central = z if cls=='H' else -z
            compatible = set()
            for w in S:
                total = t+z+w
                if total != -central:
                    continue
                cap = 4-cost(m,w,total)
                compatible.update(i for i in range(5) if i+cap>=5)
            if cls=='L':
                assert 3 in compatible
                minority3.add(z)
            elif 3 in compatible:
                majority3.add(z)
            if m=='P':
                assert (2 in compatible)==(cls=='L' and z==t)
            n += 1
        assert minority3==set(S) and majority3
        for u,q in product(S,repeat=2):
            assert any(abs(u+q+z)==1 and
                       ((u+q+z == z and z in majority3) or
                        (u+q+z != z and z in minority3)) for z in S)
            n += 1
    return n


if __name__ == '__main__':
    print('Directed branch cases',branches())
    print('Same-side profile checks',singleton())
