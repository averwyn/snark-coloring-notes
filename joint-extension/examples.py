"""Independent incidence search, explicit witnesses and raw edge checks.
Run with --emit to rebuild the text examples. Default mode checks the copies.
"""
import sys
from itertools import product
from pathlib import Path
from functools import lru_cache
here=Path(__file__).resolve().parent
def check(ok):
    if not ok:raise ValueError("certificate check failed")
def graph6(s):
    z="".join(format(ord(i)-63,"06b") for i in s[1:])
    return [(i,j) for j in range(ord(s[0])-63) for i in range(j) if z[j*(j-1)//2+i]=="1"]
R=graph6("MSP@PGOC?Q?o?M?L?")
H=[(0,1),(0,2)]+[(i,j) for i,z in [(1,(3,4)),(2,(5,6)),(3,(5,6)),(4,(5,6))] for j in z]
C=[(0,1),(1,2),(2,3),(3,4),(0,4)]
def edge(i,j):return min(i,j),max(i,j)
def shift(labels,d):return {(u+d,v+d):a for (u,v),a in labels.items()}

class Search:
    def __init__(self,k):
        self.k=k
        self.states=[(b,d,h) for b in [0,1] for d in range(b,b+3)
                     for h in range(1 if d in (0,3) else k)]
        self.words=[]
        for x in product([0,1],repeat=3):
            d=sum(x)
            for h in ([(0,0,0)] if d%3==0 else product(range(k),repeat=3)):
                if d%3 and (sum(h)!=k-1 or all(h)):continue
                self.words.append(tuple(self.states.index((x[i],d,h[i])) for i in range(3)))
        self.compat=[]
        for b,d,h in self.states:
            self.compat.append({j for j,(x,y,z) in enumerate(self.states)
                                if x==b and y!=d and (d in (0,3) or y in (0,3) or z+h>=k)})
    def bit(self,s):
        return self.states[s][0]
    def feasible(self,n,edges,conditions):
        # Each local vertex has at most one port. Put its state at position 2.
        adj=[[] for _ in range(n)]
        for i,j in edges:
            adj[i].append(j)
            adj[j].append(i)
        check(all(len(adj[i])==3-(i in conditions) for i in range(n)))
        arcs=[[(v,adj[v].index(i))for v in b] for i,b in enumerate(adj)]
        dom={i:[w for w in self.words if i not in conditions or w[2] in conditions[i]] for i in range(n)}
        def solve(d,chosen):
            if not d:return chosen
            u=min(d,key=lambda i:len(d[i]))
            for w in d[u]:
                dd=d.copy()
                del dd[u]
                for i,(v,j) in enumerate(arcs[u]):
                    if v in dd:
                        dd[v]=[q for q in dd[v] if q[j] in self.compat[w[i]]]
                        if not dd[v]:break
                else:
                    found=solve(dd,{**chosen,u:w})
                    if found is not None:return found
        sol=solve(dom,{})
        if sol is not None:
            return ({edge(i,j):self.bit(sol[i][adj[i].index(j)]) for i,j in edges},
                    {i:sol[i][2] for i in conditions})
    def one(self,n,edges,children):
        # Map every feasible exact output state to one complete realization.
        allowed={i:{j:next(iter(a),None) for j,r in enumerate(self.compat) if (a:=r & w.keys())}
                 for i,w in children.items()}
        table={}
        for s in range(len(self.states)):
            sol=self.feasible(n,edges,{0:{s},**allowed})
            if sol is None:continue
            bits,boundary=sol
            off=n
            for i,t in children.items():
                child=t[allowed[i][boundary[i]]]
                bits[i,off]=self.bit(boundary[i])
                bits.update(shift(child,off))
                off+=max(max(e) for e in child)+1
            table[s]=bits
        return table
    def mask(self,tab):
        return sum(1<<i for i,r in enumerate(self.compat) if r & tab.keys())
    def calc(self):
        h=self.one(7,H,{})
        v=self.one(5,C,{i:h for i in range(1,5)})
        a=self.one(5,C,{1:v,2:h,3:h,4:v})
        print("Direct word search for k =",self.k,"offers H,V =",self.mask(h),self.mask(v),
              "exact A states =",len(a))
        if self.k==5:
            check((self.mask(h),self.mask(v),len(a))==(3991353,3179553,0))
            return
        check(len(a)==26)
        u,w=next((u,w) for u in a for w in h if u in self.compat[w])
        core={**a[u],**shift(h[w],85),(0,85):self.bit(u)}
        res=self.feasible(14,R,{0:set(i for i,r in enumerate(self.compat) if r & a.keys()),
                                1:set(i for i,r in enumerate(self.compat) if r & h.keys())})
        inside,bd=res
        u=min(self.compat[bd[0]] & a.keys())
        w=min(self.compat[bd[1]] & h.keys())
        graph={**a[u],**shift(h[w],85),**shift(inside,92),
               (0,92):self.bit(u),(85,93):self.bit(w)}
        return core,graph

def certificate(labels, n, bound, bridges):
    adj=[set() for _ in range(n)]
    for (u,v),bit in labels.items():
        check(0<=u<v<n and bit in (0,1) and v not in adj[u])
        adj[u].add(v)
        adj[v].add(u)
    check(all(len(y)==3 for y in adj))
    d=[sum(labels[edge(i,j)] for j in x) for i,x in enumerate(adj)]
    check(all(d[i]!=d[j] and not adj[i]&adj[j] for i,j in labels))
    def connected(skip):
        q=[0]
        seen={0}
        for i in q:
            for j in sorted(adj[i]-seen):
                if edge(i,j)!=skip:
                    seen.add(j)
                    q.append(j)
        return len(q)==n
    check(connected(None))
    count=sum(not connected(e) for e in labels)
    check(bool(count)==bridges)
    left={i for i,z in enumerate(d) if z in (1,2)}
    longest=0
    while left:
        q=[left.pop()]
        twice=0
        for u in q:
            a={j for j in adj[u] if d[j] in (1,2)}
            check(len(a)<=2)
            twice+=len(a)
            q.extend(a&left)
            left-=a
        check(twice==2*(len(q)-1))
        longest=max(longest,len(q))
    check(longest==bound)
    print(n,"vertices,",len(labels),"edges,",count,"bridges, longest mixed path",longest)
    data="# Vertices numbered from zero. Each line gives u v bit.\n"
    data+="".join(f"{u} {v} {labels[u,v]}\n" for u,v in sorted(labels))
    file=here/f"G{n}.txt"
    if "--emit" in sys.argv:file.write_bytes(data.encode("ascii"))
    check(file.read_text(encoding="ascii")==data)
def tree_example():
    links=[(0,7),(7,3),(8,5),(5,9)]
    e=[(0,1),(0,2),(1,3),(1,4),(2,5),(2,6),(4,7),(4,8),(6,9),(6,10)]
    e+=[(u,i) for i,z in enumerate(links,11) for u in z]
    e+=[(x,i) for i,x in enumerate([3,8,9,10,10],15)]
    for j,(u,v) in enumerate([(11,13),(12,14),(15,18),(16,18),(16,19),(17,19),(15,17)]):
        o=20+14*j
        e.extend([(u,o),(v,o+1)]+[(x+o,y+o) for x,y in R])
    b=(here/"ranks"/"routes-example.txt").read_text("ascii").splitlines()[-1].split()[-1]
    check(len(b)==len(e))
    return dict(zip(sorted(e),map(int,b)))

if __name__=="__main__":
    Search(5).calc()
    c,g=Search(6).calc()
    certificate(c,92,6,True)
    certificate(g,106,6,True)
    certificate(tree_example(),118,4,False)
