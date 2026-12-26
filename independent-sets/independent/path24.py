"""A triangle-free snark with no feasible set having only paths of order <= 3."""
from certificate import graph, verified, all_sets
from independent import pieces, solve
from itertools import product
if not __debug__: raise RuntimeError('Run with assertions on')
g6='W??Y?EO??CCAP??Bo@A?`G???_HO???_G@?G???{O??AG?@'
a=graph(g6)
e,pm=verified(a)
print('Graph6',g6)
print('Complementary 2-factors',pm)
V=set(range(len(a)))
total=maximal=p3=tries=0
p4=None
for S in all_sets(a,V):
    total+=1
    if not all(a[v]&set(S) for v in V-set(S)): continue
    maximal+=1
    cc=pieces(a,set(S))
    if cc is None or any(t.cycle for t in cc): continue
    h=max(len(t.vertices) for t in cc)
    if h==4 and p4 is None:
        bits,_=solve(a,S)
        if bits:
            p4=S
            print('Witness for order four',S,''.join(str(bits[f]) for f in e))
    if h>3: continue
    p3+=1
    for x in product(range(2), repeat=len(S)-1):
        b=dict(zip(S,(0,)+x))
        tries+=1
        for t in cc:
            k=sum(b[s]^t.side[v] for s,v in t.links)
            if min(k,len(t.links)-k)!=1: break
        else: raise AssertionError(S)
    assert solve(a,S)[0] is None
print('All',total,'maximal',maximal,'path order <=3',p3,'bit choices up to complementation',tries)
assert p4 is not None and tries>0
