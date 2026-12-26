"""Use after or alongside check.py. No assumptions on the row list."""
from itertools import combinations, product
from check import D, V, Z, O, N, bits, image, has, pairs, transpose, need

def two_way_check():
    # A pair of principal offers has four possible bit inputs.
    X={is_:tuple(O(D[is_[0]][a],D[is_[1]][b])
                 for a,b in product(range(2),repeat=2))
       for is_ in pairs(range(len(D)),2)}
    tests={O(x,y) for x,y in pairs(V,2)}
    def moves_only(m):
        return all(has(image(x,m),Z) for x in tests)
    total=0
    for L,R in product(X.values(),repeat=2):
        for p,q in combinations(range(8),2):
            # With the first bit zero, the other three bits encode 0,...,7.
            # Simultaneous complementation sends the index to 15-index.
            m=[(1<<22)-1 for i in N]
            for z in (p,q,15-p,15-q):
                for i in bits(L[z//4]):
                    m[i]&=~R[z%4]
            need(not(moves_only(m) and moves_only(transpose(m))),
                 'two competing obstructions')
            total+=1
    need(total==36288)
    print('Two-way propagation alone excludes two exceptional pairs in',total,'tests.')
if __name__=='__main__':two_way_check()
