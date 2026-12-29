"""A direct check of the six-vertex distinction. No graph libraries."""
from itertools import product
from base import S,M,W,P

edges=[(0,1),(0,2),(1,3),(2,4),(2,5),(3,4),(3,5)]
neighbors=[[b if a==v else a for a,b in edges if v in (a,b)]for v in range(6)]
assert neighbors==[[1,2],[0,3],[0,4,5],[1,4,5],[2,3],[2,3]]
assert all(not set(neighbors[i]).intersection(neighbors[j])for i,j in edges)
for e in edges:
    reached={0}
    for _ in range(5):
        for a,b in edges:
            if (a,b)!=e and (a in reached or b in reached):
                reached.update((a,b))
    assert len(reached)==6
assert all((i in (1,4,5))!=(j in (1,4,5)) for i,j in edges if 0 not in (i,j))
def check_without():
    # Fix both end states, then enumerate all incidence words respecting the marks.
    for i,j in product([0,21],repeat=2):
        for a,b,c in W:
            if not (M[i]>>a&1):continue
            def permitted(x):
                return any(M[j]>>u&M[x]>>v&P>>w&1 for u,v,w in W)
            assert not (permitted(b) and permitted(c))
    print("All four ordered saturated-bit pairs excluded after deletion.")

def check_with():
    choices=[[w for w in W if v not in (1,4,5)or P>>w[2]&1]for v in range(6)]
    partial={}
    def visit(k):
        if k==len(order):return True
        v=order[k]
        for w in choices[v]:
            if all(j not in partial or M[w[pos]]>>partial[j][neighbors[j].index(v)]&1
                    for pos,j in enumerate(neighbors[v])):
                partial[v]=w
                if visit(k+1):return True
                del partial[v]
        return False
    order=[0,1,2,3,4,5]
    roots=choices[0]
    realized=set()
    for i in range(22):
        choices[0]=[row for row in roots if row[2]==i]
        partial.clear()
        if visit(0):realized.add(i)
    assert 0 in realized and 21 in realized
    caps=[max(S[i][2]for i in realized if i not in (0,21)and (S[i][0]==S[i][1]-1)==t)
          for t in (True,False)]
    assert caps==[3,3]
    print('Attainable free states',sorted(realized))
    print('Both saturated bits attained. Maximum mixed capacities',caps)
if __name__=='__main__':
    check_without()
    check_with()
