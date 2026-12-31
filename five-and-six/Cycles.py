# SPDX-License-Identifier: MIT
"""Odd cycle packing with integer weights measured in quarters."""
from itertools import combinations, permutations
from collections import Counter
from Six import edge

def skeleton():
    pair=((0,1),(2,3),(0,2),(1,3),(0,3),(1,2))
    E={(i+4,i+5) for i in [0,2,4]}
    E.update((v,j+4) for j,z in enumerate(pair) for v in z)
    return pair,E

def skeleton_test():
    _,E=skeleton()
    used=[0]*10
    def recurse(i,L):
        if i==len(L):return 1
        a,b=L[i]
        count=0
        for c in [1,2,4]:
            if c&(used[a]|used[b]):continue
            used[a]|=c;used[b]|=c
            count+=recurse(i+1,L)
            used[a]^=c;used[b]^=c
        return count
    assert len(E)==15 and recurse(0,sorted(E))==0

def route(start,n,i,j):
    assert i!=j and n in (2,3)
    return [start+i,start+(3 if n==2 else 4+3-i-j),start+j]

def ring(C):
    return [edge(a,b) for a,b in zip(C,C[1:]+C[:1])]

def seed():
    pair,E=skeleton()
    mult=Counter()
    for S in combinations(range(10),5):
        for T in permutations(S[1:]):
            if T[0]>T[-1]:continue
            X=(S[0],)+T
            if not set(ring(X))<=E:continue
            mult.update(ring(X))
            line=[]
            for k,y in enumerate(X):
                if y<4:line.append(74+y)
                else:
                    port=lambda v:pair[y-4].index(v) if v<4 else 2
                    line.extend(route(78+7*(y-4),3,port(X[k-1]),port(X[(k+1)%5])))
            yield 1,line
    assert mult==Counter({e:4 for e in E})

def packing():
    for i,(a,b) in enumerate([((34,3),(53,2)),((29,2),(41,2)),((46,3),(22,3))]):
        U=68+2*i
        for t in [a,b]:
            yield 2,[U]+route(*t,1,2)+[U+1]
        for j in (1,2):
            path=route(*a,0,j)+[U+j-1]+route(*b,j,0)
            if i:
                yield 2,[58+2*i]+path+[59+2*i]
            else:
                # Opposite diagonals 58--59 and 64--65 in the subdivided K4.
                Q={(58,59):[],(64,65):[],(58,64):[0,5,1],(59,64):[6,11,7],
                   (58,65):[12,18,13],(59,65):path}
                for x,y,z in combinations([58,59,64,65],3):
                    yield 1,[x]+Q[x,y]+[y]+Q[y,z]+[z]+Q[x,z][::-1]
    for i in (1,2):
        yield 2,[66,12+2*i,18+i,13+2*i,67]
    yield from seed()

def audit(edges,cycles):
    load=Counter()
    total=0
    for w,C in cycles:
        assert type(w) is int and w>0 and len(C)>=3 and len(C)%2==1 and len(C)==len(set(C))
        for e in ring(C):load[e]+=w
        total+=w
    assert set(load)<=set(edges) and max(load.values())<=4 and total==44
    return len(load)

if __name__=="__main__":
    from Six import graph
    g=graph()
    skeleton_test()
    packed=list(packing())
    print(len(packed),"odd cycles, total weight 11,",audit(g.E,packed),"edges used")
