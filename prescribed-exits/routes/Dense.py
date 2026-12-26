"""Endpoint table for the minimum-degree-two branch theorem."""
from BipartiteN import M,N,U,B,C,offer,image,product,need
P=3995577
def extend(a,m):
    return tuple(image(offer(x,m),M)for x in a)

# A terminal leading to an ordinary leaf, or the free position of
# a retained vertex, needs no relation to any other retained vertex.
for u,v in product((P,N),repeat=2):
    need(image(offer(u,v),M)==U)
    need(image(offer(U,u),M)==U)
    need(all(offer(u,v)&x for x in (P,N)))
for m in (P,N,U):
    need(m&1 and m>>21&1 and all(m&v for v in B))
for x,y,z in product((0,1),repeat=3):
    need(bool(offer(C[x],C[y])&C[z])==(x+y+z in (1,2)))
ends=[1,1<<21]+B
total=0
for size in range(1,6):
    counts={}
    for seq in product((P,N),repeat=size):
        t=M
        for m in seq:t=extend(t,m)
        if size==5:need(t==(U,)*22)
        if size>=3:need(t[0]&1)
        bad={(i,j)for i,x in enumerate(ends)for j,y in enumerate(ends)
             if not image(x,t)&y}
        expected=({(2,4),(4,2)} if size==1 else
                  {(0,0),(1,1)} if seq==(P,P) else set())
        need(bad==expected)
        total+=25
        counts[len(bad)]=counts.get(len(bad),0)+1
    print("Length",size+1,"words by number of failing endpoint pairs",sorted(counts.items()))
need(extend((U,)*22,P)==extend((U,)*22,N)==(U,)*22)
print("Verified",total,"endpoint tests and closure for both masks.")
