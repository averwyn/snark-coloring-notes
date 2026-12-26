"""Prove that the bipartite index of the chain T_k is exactly 3k."""
from itertools import product
from Chain import G, chain, edges, need

def cost(graph,ports):
    # Each factor consists of a scope and a table keyed by assignments to it.
    factors=[(e,{(i,j):int(i==j)for i,j in product((0,1),repeat=2)}) for e in sorted(edges(graph))]
    loose=set(graph)-set(ports)
    def variables(v):
        return {u for scope,row in factors if v in scope for u in scope}
    def lookup(terms,assignment):
        return sum(row[tuple(assignment[u] for u in scope)] for scope,row in terms)
    while loose:
        v=min(loose,key=lambda u:(len(variables(u)),u))
        out=tuple(sorted(variables(v)-{v}))
        active=[(s,r)for s,r in factors if v in s]
        table={}
        for p in product((0,1),repeat=len(out)):
            assignment=dict(zip(out,p))
            table[p]=min(lookup(active,assignment|{v:i})for i in (0,1))
        factors=[(s,r)for s,r in factors if v not in s]+[(out,table)]
        loose.remove(v)
    result=[]
    for bits in product((0,1),repeat=len(ports)):
        assignment=dict(zip(ports,bits))
        if any(assignment[u]!=x for u,x in zip(ports,bits)):
            result.append(float("inf"))
        else:
            result.append(lookup(factors,assignment))
    return result

def tables():
    H,_=chain(3)
    for i in range(3):
        graph={u:{v for j,v in H[i,u] if j==i}for j,u in H if i==j}
        ports=([16,19,8,12] if i>0 else [])+([3,8,5,4] if i<2 else [])
        yield cost(graph,ports)

def seam(x):
    return [min(x[i]+4-(i^j).bit_count()for i in range(16))for j in range(16)]

def extend(x,mid):
    return seam([min(x[j]+mid[j*16+i]for j in range(16))for i in range(16)])

def close(x,end):
    return min(u+v for u,v in zip(x,end))

if __name__=='__main__':
    start,mid,end=tables()
    a=seam(start)
    b=extend(a,mid)
    need(cost(G,[])==[3])
    need(close(a,end)==6 and close(b,end)==9)
    need(extend(b,mid)==[x+3 for x in b])
    print('First incoming vector',a)
    print('Second incoming vector',b)
    print('Verified base values 3, 6, 9 and additive shift by 3.')
