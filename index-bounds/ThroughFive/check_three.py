# SPDX-License-Identifier: MIT
"""Index 3. Partition twelve physical incidences, then forget their IDs."""
from itertools import combinations
from pathlib import Path
import sys


def group(slots=tuple(range(12))):
    if not slots:
        yield ()
        return
    for size in range(3, len(slots)+1, 3):
        for others in combinations(slots[1:], size-1):
            used=(slots[0],)+others
            w=''.join(str(i//2) for i in used)
            if size==3 and len(set(w))<3:
                continue
            for child in group(tuple(i for i in slots if i not in used)):
                yield (w,)+child


def allowed(W):
    # Take every combination of switch bits on explicit vertices,
    # allowing each word to choose the cheaper side.
    for u in range(1,63):
        shifted={str(j) for j in range(6) if u>>j&1}
        m=sum(len(shifted & set(p))==1 for p in ('01','23','45'))
        q=0
        for w in W:
            n=sum(i in shifted for i in w)
            q+=min(n,len(w)-n)
        if q<m or q+m<2:
            return False
    return True


def audit(file):
    if not __debug__:
        raise RuntimeError('Assertions required')
    rows=[tuple(r.split()) for r in Path(file).read_text(encoding='ascii').splitlines()]
    assert all(r[0]=='-' for r in rows)
    all_lists={tuple(sorted(g)) for g in group()}
    expect={w for w in all_lists if allowed(w)}
    assert {r[1:] for r in rows}==expect and len(rows)==len(expect)==227
    n=0
    for W in expect:
        free=sum(len(w)!=3 or any(p in w for p in ('01','23','45')) for w in W)
        n+=2**free
    print('Index three',len(all_lists),'before switch tests,',len(expect),'layouts,',n,'roots')
    assert n==1360


if __name__=='__main__':
    audit(sys.argv[1] if len(sys.argv)>1 else 'three.txt')
