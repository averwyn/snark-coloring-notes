# SPDX-License-Identifier: MIT
"""Local witnesses for the one-sided matching theorem. Python 3.10+."""
from itertools import product
from collections import Counter

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def attachments(left, right):
    # 0..3 are the four terminals, 4..6 the leaves. 7,8 are
    # the outside contacts of 0 and 3, and 9 meets the central leaf.
    e = [(0,2),(1,3),(0,4),(1,4),(1,5),(2,5),(2,6),(3,6),
         (0,7),(3,8),(5,9)]
    if left:
        e.append((7,9))
    if right:
        e.append((8,9))
    ext = [4,6]+[7]*(2-left)+[8]*(2-right)+[9]*(2-left-right)
    return e, ext


def totals(e, ext, bits, n=10):
    assert len(e)+len(ext) == len(bits)
    d = [0]*n
    for (u,v), b in zip(e, bits):
        d[u] += b
        d[v] += b
    for u,b in zip(ext,bits[len(e):]):
        d[u] += b
    return d


def patterns(e, ext):
    out = set()
    for bits in product((0,1), repeat=len(e)+len(ext)):
        d = totals(e, ext, bits)
        if all(d[u]!=d[v] for u,v in e) and all(
                d[u]%2 == int(u!=9) for u in ext):
            out.add(bits[len(e):])
    return out


def trees(e, ext, n):
    # The two different chambers receiving 4 and 6 are named 0 and 1.
    # All other assignments of chamber names are included, even if equivalent.
    for tail in product(range(n), repeat=len(ext)-2):
        labels=(0,1)+tail
        arcs = [(x,y) for x,y in e if min(x,y)>=7]
        arcs += [(x,y) for x,y in zip(ext,labels) if x>=7]
        vertices = {7,8,9} | set(range(n))
        assert len(arcs)==len(vertices)-1

        def reach(root, remove=None):
            seen = {root}
            changed = True
            while changed:
                before = len(seen)
                for a,b in arcs:
                    if remove not in (a,b) and (a in seen or b in seen):
                        seen.update((a,b))
                changed = len(seen)>before
            return seen

        if reach(9)!=vertices:
            continue
        if 1 in reach(0,9):
            continue
        if 1 not in reach(9,7) or 0 not in reach(9,8):
            continue
        yield labels


def test_chambers():
    total=0
    for a,b in product((0,1), repeat=2):
        e,ext=attachments(a,b)
        n=4-a-b
        options=patterns(e,ext)
        even={q for q in product((0,1), repeat=n) if sum(q)%2==0}
        bad=Counter()
        for labels in trees(e,ext,n):
            have={tuple(sum(t for t,h in zip(bits,labels) if h==i)%2
                        for i in range(n)) for bits in options}
            miss=even-have
            assert len(miss)<=1, (a,b,labels,miss)
            bad[len(miss)]+=1
            if a and b:
                assert labels==(0,1,0,1) and miss=={(1,1)}
        assert sum(bad.values())>0
        total+=sum(bad.values())
        print('Adjacencies',a,b,'patterns',len(options),
              'trees',sum(bad.values()),'one missing',bad[1])
    print('Total labeled chamber trees',total)


def witnesses():
    rules=['10100101110','01101001110','11011110110']
    expected=['3022111','2203111','2332121']
    for a,b in product((0,1),repeat=2):
        e,ext=attachments(a,b)
        for u,v,w in product((0,1),repeat=3):
            if (a and u!=w) or (b and v!=w):
                continue
            at={4:0,6:0,7:u,8:v,9:w}
            for j,value in enumerate((u,v,w)):
                if value:
                    continue
                bits=tuple(map(int,rules[j]))+(w,)*(a+b)+tuple(at[x] for x in ext)
                d=totals(e,ext,bits)
                assert d==list(map(int,expected[j]))+[1+2*u,1+2*v,2*w]
                assert all(d[x]!=d[y] for x,y in e)
    # The exceptional assignment in the case of both adjacencies.
    e,ext=attachments(1,1)
    bits=tuple(map(int,'00001110101100011'))
    d=totals(e,ext,bits)
    assert d==[1,1,2,0,0,3,1,3,1,2]
    assert all(d[u]!=d[v] for u,v in e)
    assert bits[len(e):]==(0,0,1,1)
    # Four leaves in a cycle and three leaves in a path.
    for path in (False,True):
        e=[(0,2),(1,3)]
        ext=[]
        size=3 if path else 4
        for i in range(size):
            e += [(i,4+i),((i+1)%4,4+i)]
            ext.append(4+i)
        if path:
            ext += [0,3]
        center = 5 if path else 4
        for mode in (0,1):
            if path:
                text='0011001110111' if not mode else '1101111000011'
            else:
                text='00001111110111' if not mode else '11111011010010'
            bits=tuple(map(int,text))
            d=totals(e,ext,bits)
            assert all(d[u]!=d[v] for u,v in e)
            assert all(d[u]%2 == int(u>=4 and u!=center) for u in ext)
            assert d[center]==2*mode
            assert d[center] != 2*(1-mode)
            print('Path' if path else 'Cycle',mode,'sums', d[:4+size])
    print('All leaf checks passed.')


if __name__=='__main__':
    test_chambers()
    witnesses()
