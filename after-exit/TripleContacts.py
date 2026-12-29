# SPDX-License-Identifier: MIT
"""Finite checks for TripleContacts.md.
No graph order bound. The analytic part supplies the phase freedoms.
Run with python -B TripleContacts.py.
"""
from collections import Counter
from functools import lru_cache
from itertools import product, combinations

bits = (-1, 1)
names = 'bcijkyz'


def signs(n):
    return product(bits, repeat=n)


def mixed_path(*lists):
    """Ordered unmarked path with the stated lists of external spins."""
    assert len(lists) <= 5
    assert all(len(row)+(i > 0)+(i+1 < len(lists)) == 3
               for i, row in enumerate(lists))
    for edges in signs(len(lists)-1):
        sums = [sum(row)+sum(edges[max(i-1, 0):i+1])
                for i, row in enumerate(lists)]
        if all(abs(s) == 1 and (i == 0 or s != sums[i-1])
               for i, s in enumerate(sums)):
            return True
    return False


@lru_cache(None)
def success(b, c, i, j, k, y, z):
    for t in bits:
        if y == z == t:
            continue
        if mixed_path((b,c), (t,), (i,), (j,k)):
            return True
    if y != z:
        return False
    x = -y
    return mixed_path((x,b,c)) and mixed_path((x,i), (j,k))


def partitions(k=0, parts=()):
    if k == len(names):
        yield parts
        return
    for i, block in enumerate(parts):
        if len(block) < 3:
            yield from partitions(k+1, parts[:i] + (block + (k,),) + parts[i+1:])
    yield from partitions(k+1, parts + ((k,),))


def models(block):
    """Pairs and triples allow equality or a specified opposite pair."""
    return ((), *combinations(block, 2))


def admissible(block, opposite, signs):
    if opposite:
        p,q = opposite
        return signs[p] == -signs[q]
    return len({signs[p] for p in block}) == 1

def label(parts, choices):
    return tuple(sorted((''.join(names[i] for i in block),
                         ''.join(names[i] for i in pair))
                        for block, pair in zip(parts, choices)))


def variants(parts, choices):
    for b, j, y in product(((0,1),(1,0)), ((3,4),(4,3)), ((5,6),(6,5))):
        perm = (*b, 2, *j, *y)
        def relabel(values):
            return tuple(tuple(sorted(perm[p] for p in block)) for block in values)
        yield label(relabel(parts), relabel(choices))


def obstruction(parts, choices):
    # Record one spin for each singleton or positive pair.
    reps = [block[0] for block,pair in zip(parts,choices) if len(block) < 3 and not pair]

    projections = set()
    for spins in signs(7):
        if not success(*spins):
            continue
        if all(admissible(block, pair, spins)
               for block, pair in zip(parts, choices)):
            projections.add(tuple(spins[p] for p in reps))
    bad = set(signs(len(reps))) - projections
    for i in range(len(reps)):
        if not any(q[:i]+(-q[i],)+q[i+1:] in bad for q in bad):
            return 'free phase'
    if not bad: return 'free phase'
    return 'exception'



# Parts, opposite pairs, mixed contacts, bcijkyz, t(px)(xu)(uv).
# A and B need separate endings. Lowercase rows are the saturated
# alternatives to the switch in rows 5 and 10.
TABLE = """
 A   bj,cik,y,z   .         .    .       .
 B   b,c,iy,jkz   jk        .    .       .
 1   bc,ijy,kz    bc,kz     bc   ------+ --++
 2   bc,iy,jkz    bc,jk     bc   --+-++- --+-
 3   bc,iy,jkz    bc,iy     i    -+-++++ -+--
 4   bcj,iy,kz    iy        i    --+-+-+ -+++
 5   bcy,ij,kz    bc,kz     i    -+-+--+ -+--
 a   bcy,ij,kz    bc,ij,kz  .    -+-++-- +-+-
 6   bcy,iz,jk    bc,jk     jk   -+----- +-+-
 7   bi,cy,jkz    bi,cy     bc   --+--+- +--+
 8   biy,cz,jk    by,cz,jk  jk   -----++ -++-
 9   bjk,cy,iz    cy,iz     i    --+--+- -+++
 10  bjy,cz,ik    by,cz     i    --+--++ -+++
 b   bjy,cz,ik    by,cz,ik  .    -++--+- -+-+
"""


def decode(s):
    return tuple(names.index(a) for a in s if a != '.')


def parse(text):
    assert set(text) <= {'+','-'}
    return tuple(1 if ch == '+' else -1 for ch in text)

def certificates():
    types = {}
    count = 0
    for line in TABLE.splitlines():
        if not line.strip():
            continue
        tag, groups, negative, mixed, E, T = line.split()
        parts = tuple(map(decode,groups.split(',')))
        assert sorted(p for g in parts for p in g) == list(range(7))
        pairs = tuple(map(decode,negative.split(','))) if negative != '.' else ()
        choices = tuple(next((p for p in pairs if set(p) <= set(g)), ())
                        for g in parts)
        assert set(pairs) == set(choices) - {()}
        if tag not in ('a','b'):
            key = min(variants(parts, choices))
            assert key not in types
            types[key] = tag
        if tag in ('A','B'):
            continue
        mixed = set(decode(mixed))
        words = parse(E)
        for block,pair in zip(parts, choices):
            changed = mixed.intersection(block)
            if not changed:
                assert admissible(block, pair, words)
                continue
            assert len(block) == 2
            first,second = block
            if len(changed) == 2:
                assert pair and words[first] == words[second]
            else:
                assert pair or block in ((2,3),(2,4))
                assert words[first] == -words[second]
        b,c,i,j,k,y,z = words
        t,px,xu,uv = parse(T)
        sums = (b+c+px,px+t+xu,xu+i+uv,uv+j+k,y+z+t)
        assert abs(sums[1]) == abs(sums[4]) == 1
        assert all(a != d and not (abs(a)==abs(d)==3)
                   for a,d in zip(sums[:3],sums[1:4]))
        assert all((pos in mixed) == (abs(sums[w]) == 3)
                   for pos,w in enumerate((0,0,2,3,3,4,4)))
        count += 1
    return types, count

def count(types):
    counts = Counter()
    for blocks in partitions():
        if not any(len(block) == 3 for block in blocks):
            continue
        if any({5,6} <= set(block) or block in ((0,1,2),(2,3,4))
               for block in blocks):
            continue
        counts['partitions'] += 1
        for choices in product(*(models(block) for block in blocks)):
            counts['models'] += 1
            why = obstruction(blocks, choices)
            if why == 'exception':
                kind = min(variants(blocks, choices))
                assert kind in types, (blocks, choices, kind)
                why = 'case ' + types[kind]
            counts[why] += 1
    assert all(counts['case '+tag] for tag in types.values())
    return counts


def endings():
    count = 0
    for D in bits:
        assert success(*([D]*7))
        count += 1
        for I in bits:
            assert success(D,-D,I,D,-I,-D,-D)
            count += 1
        for U,C in signs(2):
            assert mixed_path((U,-U,D))
            assert mixed_path((D,C), (U,-U*D*C))
            count += 1
    for Y,F,G in signs(3):
        t = -F*G*Y
        assert mixed_path((F,G),(Y,t))
        for B in bits:
            C = B if F != G else -B
            V = B if F != G else Y
            assert mixed_path((B,C),(t,),(Y,V))
            count += 1
    return count


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions are needed.")
    kinds, direct = certificates()
    print(dict(count(kinds)))
    print("Certificates", direct, "Ending checks", endings())
