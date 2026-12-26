"""Finite mixed P,N checks. Run next to BipartiteN.py, standard library only."""
from BipartiteN import (
    N,U,M,B,L,T,C,end,idx,offer,image,compose,need,product
)
P=3995577
masks=[P,N,U]

def chain(maskseq):
    r=M
    for m in maskseq:
        r=tuple(image(offer(x,m),M)for x in r)
    return r

def contains(r,s):
    return all(not y&~x for x,y in zip(r,s))

def classify(maskseq):
    n=len(maskseq)
    if n==1:return 2 if maskseq==(N,) else None
    if n==2:
        return {(P,P):None,(P,N):5,(N,P):6,(N,N):3}[maskseq]
    if n==3:return 2 if chain(maskseq)!=T[4] else 4
    if n==4:return 3 if chain(maskseq)!=T[4] else 4
    return 4

R={2:T[2],3:T[3],4:T[4],5:chain((P,N)),6:chain((N,P))}
for n in range(1,6):
    stats={}
    for w in product((P,N),repeat=n):
        t=classify(w)
        code="".join("N" if x==N else "P" for x in w)
        if n==3:need(t==(2 if code in ("PPP","PPN","NPP") else 4))
        if n==4:need(t==(3 if code in ("PPPP","PPPN","NPPP","NPPN") else 4))
        stats[t]=stats.get(t,0)+1
        if t is not None:need(contains(chain(w),R[t]))
    print("Length",n+1,"class counts",stats)
need(all(image(offer(U,m),M)==U for m in (P,N)))
need(all(image(offer(a,b),M)==U for a,b in product((P,N),repeat=2)))
need(all(offer(a,b)&c for a,b,c in product(masks,repeat=3)))
need(all(offer(a,b)&c for a,b,c in product(masks,masks,C)))
need(all(i&x for i,x in product(masks,end[:5])))
need(all(r[i]>>k&1 for r in R.values() for i,k in product((0,21),repeat=2)))
need(all(any(k>>i&1 for i,k in enumerate(r))for r in R.values()))

# A virtual B1 may receive its free P or N at one outside position.
eps=end+[image(a,m)for a in (P,N)for m in L]
print("Endpoint masks",eps)
initial=(tuple(eps),True,None,((0,1),(1,0)))
seen={initial}
queue=[initial]
for v,empty,one,alt in queue:
    for j,t in R.items():
        x=tuple(image(y,t)for y in v)
        bad={(a,b)for a,p in enumerate(x)for b,q in enumerate(eps)if not p&q}
        model=set()
        if j==2:
            model.update((2+2*a,2+2*b)for a,b in alt)
            if one is not None:model.add((1-one,1-one))
        need(bad==model)
        for bit,m in enumerate(L):
            z=(tuple(image(p,m)for p in x),False,bit if empty and j==2 else None,
               tuple((a,1-b)for a,b in alt if j==2 and bit==b))
            if z not in seen:
                seen.add(z)
                queue.append(z)
print("Mixed prefix states",len(seen),"endpoint tests",len(seen)*len(R)*len(eps)**2)
steps={compose(m,r)for m in L for r in R.values()}
closed=steps.copy()
while True:
    need(all(any(x>>i&1 for i,x in enumerate(r))for r in closed))
    new=closed|{compose(a,b)for a in closed for b in steps}
    if new==closed:
        break
    closed=new
print("Circuit steps",len(steps),"closed products",len(closed))
print("Mixed split checks passed.")
