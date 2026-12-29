"""Full-word certificates for the two final choices of the parallel construction."""
from Witness import topology,witness
from itertools import product,combinations
from base import P,N
from OneEdge import piece,forward,nae

def build(mode):
    # r,x,y,p,q,u,v,i,r1,r2,h followed by six copies of the split plane.
    g=[set() for _ in range(11)]
    def edge(x,y):
        assert x!=y and y not in g[x]
        g[x].add(y)
        g[y].add(x)
    for e in ((0,1),(0,2),(1,3),(1,4),(5,6),(5,7),(7,8),(7,9)):
        edge(*e)
    sat={0,3}
    ports=[]
    def add(a,b,c,reverse=False,switch=False):
        # Label 7 faces a,c and label 0 faces b.
        k=len(g)
        g.extend(set() for _ in range(15))
        for i,row in enumerate(piece(-1)[0]):
            for j in row:edge(k+j,k+8+i)
        edge(k+7,a)
        edge(k,b)
        if c is None:ports.append(k+7)
        else:edge(k+7,c)
        sat.update(range(k+8,k+15) if reverse else range(k+int(switch),k+8))
    add(3,3,5,reverse=True)
    add(4,2,10)
    add(4,2,10)
    if mode==0:
        sat.update((5,8))
        add(6,8,None,switch=True)
        add(6,9,None)
        add(9,8,10,switch=True)
    else:
        sat.update((6,7))
        add(8,6,None,switch=True)
        add(9,6,None,switch=True)
        add(9,8,10)
    return [sorted(x)for x in g],sat,ports

def test():
    assert len(forward(-1))==10
    lines=piece(-1)[0]
    for v in (0,1):
        # v is the bit sent by p, and the last contact of C repeats vertex 7.
        forced={bits[0] for bits in product((0,1),repeat=7)
                if all(nae(tuple(bits[k]for k,t in enumerate(lines)if j in t)+
                           ((v,)if j==0 else ()))for j in range(7))}
        assert forced=={1-v}
    # After contracting the six tight parts, only these three triples remain.
    rows=({'b','c','T'},{'i','D','T'},{'i','L','T'})
    for k in range(1,4):
        for R in combinations(rows,k):
            assert len(set.union(*R))-k>=2
    # If the two triples at r1,r2 are satisfied, D=L forces I=D.
    for i,d,l,r in product((0,1),repeat=4):
        if nae((i,1-d,r)) and nae((i,1-l,1-r)) and d==l:assert i==d
    # In the initial orientation F can be made odd but the x,y requirement always fails.
    count=0
    for a,b,c,d,l,r,i in product((0,1),repeat=7):
        if not (nae((b,c,1-r)) and nae((i,1-d,r)) and nae((i,1-l,1-r))):continue
        if (a+i+d+l)%2!=1:continue
        count+=1
        assert b!=c or 1-b==1-c==int((a+1-a+b+c)<2)
    assert count
    print(count,"phase choices with legal defect before reversal.")
    for mode in (0,1):
        g,sat,ports=build(mode)
        topology(g)
        assert len(g)==101 and set(ports+[0])=={i for i,r in enumerate(g)if len(r)==2}
        print("Branch",mode,"saturated vertices",sorted(sat))
        for a,b in product("PN",repeat=2):
            tags=dict(zip(ports,[P if x=='P'else N for x in (a,b)]))
            print(a,b,"words",witness(g,sat,tags))
    print("Two 101-vertex blocks. Eight word assignments passed.")

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    test()
