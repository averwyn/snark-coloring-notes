"""Check the local phase-rank implications in OnePair.md."""
from itertools import product, combinations


def labels():
    # Parts 0, 1, 2 are C, b, c. The chosen Y position may meet one of them.
    for j in range(4):
        n = max(2,j) + 1
        for k in range(5):
            for common in combinations(range(n), k):
                F = set(common) | set(range(n, n+4-k))
                nall = n+4-k
                positions = (0,0,1,2,j,*F)
                if all(positions.count(i)<=3 for i in range(nall)):
                    yield j, F, nall, positions


def systems(n, positions):
    for ks in [(),(2,),(3,),(2,2)]:
        for ids in product(range(len(ks)+1), repeat=n):
            if any(ids.count(i)<2 for i in range(1, len(ks)+1)):
                continue
            blocks = [{j for j,s in enumerate(ids) if s==i}
                      for i in range(1,len(ks)+1)]
            blocks.extend({j} for j,s in enumerate(ids) if not s)
            weights = list(ks)+[1]*ids.count(0)
            if all(sum(a in C for a in positions)<=3*k for C,k in zip(blocks,weights)):
                yield blocks, weights


def fails(rows, blocks, weights):
    size = sum(all(sum(b*len(C&R) for b,R in zip(coeff,rows))%2==0
                   for C in blocks)
               for coeff in product((0,1),repeat=3))
    return size>2**sum(k-1 for k in weights)


def test():
    total = failed = minus = nneg = 0
    for j, F, n, positions in labels():
        for blocks, weights in systems(n,positions):
            # Potential subgraphs of difference two or three include unions
            # of entire components and singleton parts separately.
            pieces = [C for C,w in zip(blocks,weights) if w==2]
            two = pieces + list(map(set, combinations(range(n),2)))
            three = ([C for C,w in zip(blocks,weights) if w==3]
                     + [C|{i} for C in pieces for i in range(n) if i not in C]
                     + list(map(set,combinations(range(n),3))))
            if any(F|{1,2}<=C for C in two) or any(F|{0,1,2}<=C for C in three):
                continue
            if j!=0:
                total += 1
                if fails((F,{1,2},{0,j}),blocks,weights):
                    failed += 1
                    if not any({0,1,2,j}<=C for C in two):
                        assert any(not C&D and {0,j}<=C and {1,2}<=D
                                   and len(F&C)==len(F&D)==2
                                   for C in two for D in two)
            if j not in (1,2):
                nneg += 1
                if fails((F,{1,2},{1,j}),blocks,weights):
                    minus += 1
                    assert (any({1,2,j}<=C for C in two)
                            or any(F|{1,2,j}<=C for C in three))
    print(total, "positive-product partitions and", failed, "rank failures classified.")
    print(nneg, "negative-product partitions and", minus, "rank failures classified.")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    test()
