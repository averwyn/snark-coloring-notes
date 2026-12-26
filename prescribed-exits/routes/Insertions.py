"""Path table for arbitrary oriented 60-piece insertions. Standard library."""
from itertools import product
from BipartiteN import N,U,M,B,C,need,offer,image,idx

R=tuple(U if i in (0,10,15,21) else N for i in idx)
transpose=tuple(sum(1<<j for j in idx if R[j]>>i&1)for i in idx)
relation=[M,R,transpose]
need(all(R[i]==U and transpose[i]==U for i in (0,21)))
def feasible(counts,types):
    a=B[counts[0]]
    for j,t in enumerate(types):
        a=image(a,relation[t])
        if j+2<len(counts):
            a=offer(a,C[counts[j+1]])
    return bool(a & B[counts[-1]])

for n in range(2,6):
    profiles=[v for v in product(range(3),*([range(2)]*(n-2)),range(3))
              if feasible(v,(0,)*(n-1))]
    bad=[(v,t)for v in profiles for t in product(range(3),repeat=n-1)
         if not feasible(v,t)]
    print("Order",n,"profiles",len(profiles),"tests",len(profiles)*3**(n-1),
          "exceptions",len(bad))
    if n<5:
        need(not bad)
        continue
    need(len(bad)==4)
    for v,t in bad:
        if v[0]!=1:
            v=v[::-1]
            t=tuple((3-x if x else 0)for x in t[::-1])
        if v[1]==1:
            v=tuple((2 if i in (0,n-1) else 1)-s for i,s in enumerate(v))
        need(v==(1,0,1,0,2) and t==(1,0,0,0))
    # Flipping a bit at one incidence of an additional replaced edge
    # from the exceptional path to a saturated vertex restores feasibility.
    for j,x in enumerate(v):
        for y in (x-1,x+1):
            if 0<=y<=(2 if j in (0,n-1) else 1):
                need(feasible(v[:j]+(y,)+v[j+1:],t))
print("One exceptional pattern up to reversal and complementation.")
print("Every extra insertion meeting the path removes the exception.")
