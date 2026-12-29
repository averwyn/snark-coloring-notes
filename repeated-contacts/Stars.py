"""Check the two final choices in Parallel using local words, including all saturated edges."""
from itertools import product
from base import W,S,M
from functools import lru_cache

@lru_cache(None)
def states(bit,kind):
    return [w for w in W if tuple(S[z][0] for z in w)[:len(bit)]==bit
            and (S[w[0]][1] in (0,3))==kind]
# Core vertices u,v,i,r1,r2,z. The dangling contacts at v,r1,r2 face the
# three switched/retained pieces, certified separately by the switch lemma.
edges=((0,1),(0,2),(0,5),(2,3),(2,4))
def verify(sat,assigned,fixed=None):
    adj=[[]for _ in range(6)]
    for x,y in edges:
        adj[x].append(y);adj[y].append(x)
    dom=[states(tuple(assigned.get(x,())),x in sat) for x in range(6)]
    for i,v in (fixed or {}).items():dom[i]=[w for w in dom[i] if S[w[0]][0]==v]
    def search(i,prev):
        if i==len(adj):return True
        for w in dom[i]:
            if all(y>=i or (M[w[3-len(adj[i])+k]]>>prev[y][3-len(adj[y])+adj[y].index(i)])&1
                   for k,y in enumerate(adj[i])):
                if search(i+1,prev+[w]):return True
        return False
    assert all(len(adj[i])+len(assigned.get(i,()))==3 for i in range(6))
    return search(0,[])
def main():
    n=0
    for v,l in product((0,1),repeat=2):
        a={1:(1-v,l),3:(v,v),4:(1-l,1-v),5:(0,1)}
        assert verify({0,3},a,{0:1-l})
        assert not verify({2,3},a)
        b={1:(v,v),3:(l,1-v),4:(1-v,v),5:(0,1)}
        assert verify({1,2},b,{2:v})
        n+=2
    print(n,"local extensions passed. Four invalid adjacent saturated choices rejected.")
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    main()
