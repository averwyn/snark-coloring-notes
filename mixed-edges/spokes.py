"""Explicit witnesses for the odd-cycle examples. No tables or solvers."""
from pathlib import Path
from collections import Counter
from itertools import product
from sys import argv
H=((0,2),(0,3),(1,4),(1,5),(2,6),(4,6),(2,7),(5,7),(3,8),(4,8),(7,8),(3,9),(5,9),(6,9))
def need(ok):
    if not ok:raise ValueError('bad witness')
def edge(u,v):return (min(u,v),max(u,v))
def petersen():
    f=(0,4,1,5,3,9,2,6,8,7)
    need({edge(f[u],f[v]) for u,v in H+((0,1),)}==
         {e for i in range(5) for e in (edge(i,(i+1)%5),edge(i,5+i),edge(5+i,5+(i+2)%5))})
    # Check non-Tait status after putting the deleted edge back.
    used=[0]*10
    def paint(j):
        if j==15:return True
        u,v=(((0,1),)+H)[j]
        for b in ((1,)if j==0 else (1,2,4)):
            if (used[u]|used[v])&b:continue
            used[u]|=b;used[v]|=b
            if paint(j+1):return True
            used[u]^=b;used[v]^=b
        return False
    need(not paint(0))
def build(h):
    need(h>=3 and h%2==1)
    E={}
    def put(u,v,b):
        need(u!=v and edge(u,v)not in E and b in (0,1))
        E[edge(u,v)]=b
    for i in range(3*h):
        r=i%3
        t=4*h+10*i
        c=int(h%3==0 and r==2)
        w=('11101110110100','11001111000000','10001010001001')[r]
        if c:w='00110000111111'
        put(i,(i+1)%(3*h),int(r==1))
        put(3*h+i%h,t,c)
        put(i,t+1,int(r==2))
        for (a,b),x in zip(H,w):put(t+a,t+b,int(x))
    return E
def check(E,h):
    n=34*h
    need(len(E)==51*h)
    G=[set()for _ in range(n)]
    d=[0]*n
    for (a,b),x in E.items():
        G[a].add(b);G[b].add(a)
        d[a]+=x;d[b]+=x
    need(all(len(z)==3 for z in G))
    need(all(not G[a]&G[b] and d[a]!=d[b]for a,b in E))
    need(all(d[i]==i%3 for i in range(3*h)))
    for a,b in E:
        # Every edge is individually avoidable by a return route.
        seen={a};stack=[a]
        while stack and b not in seen:
            v=stack.pop()
            for z in G[v]-seen:
                if (a,b)!=(v,z):
                    stack.append(z);seen.add(z)
        need(b in seen)
    todo={v for v,x in enumerate(d)if x in (1,2)}
    sizes=Counter()
    while todo:
        c=[todo.pop()]
        for u in c:
            for v in G[u]&todo:c.append(v);todo.remove(v)
        t=set(c)
        deg=[len(G[v]&t)for v in c]
        need(max(deg)<=2 and sum(deg)==2*len(c)-2)
        sizes[len(c)]+=1
    need(max(sizes)==(2 if h%3==0 else 3))
    print('h',h,'vertices',n,'edges',len(E),'mixed path counts',sorted(sizes.items()))
def listing(E):
    return 'u v bit\n'+''.join(f'{a} {b} {x}\n' for (a,b),x in sorted(E.items()))
if __name__=='__main__':
    petersen()
    for h in (3,5,7,9):
        E=build(h)
        check(E,h)
        if h==3:
            p=Path(__file__).with_name('G102.txt')
            if argv[1:]==['--write']:p.write_text(listing(E),encoding='ascii')
            need(p.read_text('ascii')==listing(E))
    print('Odd-cycle examples passed.')
