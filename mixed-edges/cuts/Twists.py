"""Check all lengths and arbitrary sequences of twists using finite transfer states."""
from itertools import combinations
from Chain import chain,edges,need
from ChainIndex import tables,extend,seam,close

def block(t):
    H,_=chain(3)
    return {u:{v for j,v in H[i,u]if j==i}for i,u in H if i==t}
def short(g):
    def more(path):
        for v in g[path[-1]]:
            if v==path[0] and len(path)>=3 and path[-1]>path[1]:
                yield tuple(path)
            if v>path[0] and v not in path and len(path)<6:
                yield from more(path+[v])
    return [s for u in g for s in more([u])]
def paircheck():
    for i in (0,1):
        for j in (1,2):
            for t in (0,1):
                g=block(i)
                g.update({v+26:{u+26 for u in n}for v,n in block(j).items()})
                for u,v in zip((3,8,5,4),((16,19,8,12),(19,16,8,12))[t]):
                    g[u].add(26+v)
                    g[26+v].add(u)
                cycles=[s for s in short(g)if min(s)<26<=max(s)]
                need([len(s)for s in cycles]==([6]if not t else []))
    print('All eight adjacent block cases checked.')
def swap(i):return (i&3)|((i&4)<<1)|((i&8)>>1)
def index():
    left,mid,right=tables()
    a=seam(left)
    b=extend(a,mid)
    def flip(z):return [z[swap(i)]for i in range(16)]
    need(a==flip(a) and close(a,right)==6)
    for u in (b,flip(b)):
        need(close(u,right)==9)
        need(extend(u,mid)==[x+3 for x in b])
    print('Exact index shift holds under both twists.')
def side(g,p):
    assign={min(g):0}
    q=list(assign)
    for u in q:
        for v in g[u]:
            z=assign[u]^int((min(u,v),max(u,v)) in p)
            if v in assign:
                if z!=assign[v]:return None
            else:assign[v]=z;q.append(v)
    need(len(assign)==len(g))
    return assign
def local(t):
    g=block(t)
    cycles=[s for s in short(g)if len(s)==5]
    need(len(cycles)==(8 if t==0 else 7))
    E=sorted(edges(g))
    F=[]
    for r in range(5):
        for chosen in combinations(E,r):
            y=side(g,set(chosen))
            if y is None:continue
            for f in (0,1):
                w=sum(x^f for x in y.values())
                h=sum(all(y[u]^f for u in c)for c in cycles)
                def port(l):
                    return sum((y[v]^f)<<(3-i)for i,v in enumerate(l))
                a=port([16,19,8,12]) if t else 0
                b=port([3,8,5,4]) if t<2 else 0
                F.append((a,b,w,r,h))
    return F
def step(p,row):
    q,t,m,d,c,h,s=p
    for a,b,w,r,z in row:
        x=c+min((q^a).bit_count(),(q^swap(a)).bit_count())+r
        if x<=4:yield b,(t+w)%24,min(24,m+w),min(24,d+24-w),x,(h+z)%7,s or w not in (0,24)
def cutcheck():
    L,M,R=map(local,range(3))
    print('Block assignments',len(L),len(M),len(R))
    X={(b,w%24,min(24,w),min(24,26-w),r,h%7,w not in(0,26))for a,b,w,r,h in L}
    while True:
        print('Prefix states',len(X))
        for p in X:
            for q in step(p,R):
                if q[1]==0 and q[2]==q[3]==24 and q[5]==0:need(not q[6])
        Y={q for p in X for q in step(p,M)}|X
        if X==Y:break
        X=Y
    print('No split block in a qualifying cut.')
if __name__=='__main__':
    paircheck()
    index()
    cutcheck()
