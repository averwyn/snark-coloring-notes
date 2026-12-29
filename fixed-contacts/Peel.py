"""Local checks for Induction.md and free boundary choices. Run with standard Python 3.10+."""
from itertools import product

S = (-1, 1)


def bits(n):
    return product(S, repeat=n)


def path(lists, marks):
    n = len(lists)
    assert len(marks) == n and n in (2,3)
    assert all(len(r) == 1 + (v in (0,n-1)) for v,r in enumerate(lists))
    for edges in bits(n-1):
        sums = [sum(row) + sum(edges[max(0,v-1):v+1]) for v,row in enumerate(lists)]
        if not (all(abs(x) == 1 for x in sums) and all(a != b for a,b in zip(sums,sums[1:]))):
            continue
        # A marked endpoint has the mark as its final listed off-position.
        cost = sum(1 + ((s == row[-1]) == (m == "P"))
                   for m,s,row in zip(marks,sums,lists) if m is not None)
        if n + cost <= 5:
            return True
    return False


def local():
    count = 0
    for p,j,t in bits(3):
        for m in ("P","N"):
            assert any(path(((p,t),(j,q)), (None,m)) for q in S)
            count += 1
    print("Exposed bit adjustable with one saturated branch:",count)
    count = 0
    for x,y,V in bits(3):
        for tag in (None,"P","N"):
            assert any(path(((x,p),(V,),(y,q)), (None,None,tag)) for p,q in bits(2))
            count += 1
    print("Two adjustable endpoint positions around a defect:",count)
    count = 0
    for r,s,t,v in bits(4):
        if r*s*t*v == 1:
            p = v if s == t == v else -v
            assert path(((r,p),(v,),(s,t)),(None,)*3)
            count += 1
    print("One-row defect condition with fixed signs:",count)
    count = 0
    for i,j in bits(2):
        corrected = -j
        for t in S:
            assert abs(corrected+j+t) == 1
            count += 1
    print("Split pair after adjustment of one restored saturated neighbor:",count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    local()


