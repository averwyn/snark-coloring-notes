"""A 20-vertex core with a forbidden route in either orientation."""
from PathRanks import M, N, O, S, P, Q, U, W, T, need
from itertools import product

need(all(bool(T[2][i] >> j & 1) == (S[i][0] == S[j][0])
         for i in N for j in N if (Q >> i) & (Q >> j) & 1))
for length in (3,5,6):
    need(T[length][9] == U and all(T[length][i] & Q == Q for i in (0,21)))
for a,b,c,d in product((0,1),repeat=4):
    total=a+b+c+d
    if total==2:continue
    s=1 if total<2 else 2
    v=(s-a-b,s-c-d,total if s==1 else total-3)
    need(all(x in (0,1)for x in v) and sum(v)==3-s)
print("Mixed length-two and flexible link rules and the four-bit calculation passed.")

def norm(a, b):
    return (min(a, b), max(a, b))

def adj(n, edges):
    g = [set() for _ in range(n)]
    for u, v in edges:
        need(u < v and v not in g[u])
        g[u].add(v)
        g[v].add(u)
    return [sorted(x) for x in g]

def verify_graph(n, edges, triangular=True):
    g = adj(n, edges)
    need(all(len(x)==3 for x in g))
    if triangular:
        need(all(not set(g[u]).intersection(g[v]) for u,v in edges))
    for cut in edges:
        q = [0]
        found = {0}
        for u in q:
            for v in g[u]:
                if v not in found and norm(u,v) != cut:
                    q.append(v)
                    found.add(v)
        need(len(q) == n)
    return g

tree = [(0,1),(0,2),(1,3),(1,4),(2,5),(2,6),(4,7),(4,8),(6,9),(6,10)]
links = [(0,7),(7,3),(8,5),(5,9)]
direct = tree + [(u,i) for i,x in enumerate(links,11) for u in x]
direct += [(x,i) for i,x in enumerate([3,8,9,10,10],15)]
split = [(11,13),(12,14),(15,18),(16,18),(16,19),(17,19),(15,17)]
core = verify_graph(20,direct+split)
g = adj(20,direct)
need(all(len(g[i]) == (3 if i<11 else 2 if i<15 else 1) for i in range(20)))
A = {0,3,4,5,6}
need(all((u in A)!=(v in A) for u,v in tree))
need(all((u in A)==a and (v in A)!=a for a,p in [(True,[0,7,3]),(False,[8,5,9])]
         for u,v in [(p[0],p[1]),(p[2],p[1])]))
print("Core order 20, direct branch tree order 11, both orientations see a forbidden route.")

def solve(dom, pairs):
    while True:
        changed = False
        for u,i,v,j in pairs:
            mask = 0
            for w in dom[v]:
                mask |= M[w[j]]
            new = [w for w in dom[u] if mask >> w[i]&1]
            if not new:
                return None
            if len(new) != len(dom[u]):
                dom[u] = new
                changed = True
        if not changed:
            break
    undecided = [u for u in dom if len(dom[u])>1]
    if not undecided:
        return {u:dom[u][0] for u in dom}
    u = min(undecided,key=lambda z:len(dom[z]))
    for w in dom[u]:
        sub = solve({**dom,u:[w]},pairs)
        if sub is not None:
            return sub
    return None

def find_words(g,edges,domains):
    arcs = [(u,g[u].index(v),v,g[v].index(u)) for a,b in edges for u,v in ((a,b),(b,a))]
    w = solve(domains,arcs)
    need(w is not None)
    return {(u,v):w[u][j] for u in w for j,v in enumerate(g[u])}

core_domains = {}
for u, neighbors in enumerate(core):
    def allowed(w):
        if u<11 and ((S[w[0]][1]%3==0) != (u in A-{0})):
            return False
        if u == 0 and any(S[w[i]][2] != (2 if v in (1,2) else 0)
                          for i,v in enumerate(neighbors)):
            return False
        return all(P>>w[j]&1 for j,v in enumerate(neighbors) if norm(u,v) in split)
    core_domains[u] = [w for w in W if allowed(w)]
c = find_words(core,direct,core_domains)
print("Core sums",[S[c[u,core[u][0]]][1] for u in range(20)])

code = "MSP@PGOC?Q?o?M?L?"
n = ord(code[0])-63
z = "".join(f"{ord(x)-63:06b}"for x in code[1:])
piece = [(i,j) for j in range(n)for i in range(j)if z[j*(j-1)//2+i]=='1']
p = adj(n,piece)
need(n==14 and [len(x) for x in p]==[2,2]+[3]*12)
for j in (0,1):
    p[j].append(n+j)

def tait(edges, used):
    if not edges: return True
    u,v = min(edges,key=lambda e:len(set(range(3))-used[e[0]]-used[e[1]]))
    for color in set(range(3))-used[u]-used[v]:
        used[u].add(color)
        used[v].add(color)
        if tait(edges-{(u,v)},used):
            return True
        used[u].remove(color)
        used[v].remove(color)
    return False

need(not tait(set(piece),[set() for _ in p]))
def local(i,j):
    d = {u:list(W) for u in range(n)}
    for a,t in enumerate((i,j)):
        d[a] = [w for w in W if M[t]>>w[2]&1]
    return find_words(p,piece,d)

# Certify the whole rectangle directly, without looking up table rows.
witness = {(i,j):local(i,j) for i in N for j in N if P>>i & P>>j & 1}
print("Non-Tait piece order",n,"verified state pairs",len(witness))
label = {(u,v):S[c[u,v]][0] for u,v in direct}
for index,(u,v) in enumerate(split):
    offset = 20+index*n
    w = witness[c[u,v],c[v,u]]
    for a,b in piece:
        label[offset+a,offset+b] = S[w[a,b]][0]
    label[u,offset] = S[c[u,v]][0]
    label[v,offset+1] = S[c[v,u]][0]
G = verify_graph(20+len(split)*n,sorted(label))
sums = [sum(label[norm(u,v)]for v in G[u])for u in range(len(G))]
need(all(sums[u] != sums[v] for u,v in label))
unseen = {u for u,x in enumerate(sums) if x in (1,2)}
sizes = []
while unseen:
    q = [unseen.pop()]
    total = 0
    for u in q:
        d = [v for v in G[u] if sums[v] in (1,2)]
        need(len(d)<=2)
        total += len(d)
        for v in d:
            if v in unseen:
                unseen.remove(v)
                q.append(v)
    need(len(q)<=5 and total==2*(len(q)-1))
    sizes.append(len(q))
print("Verified cubic bridgeless triangle-free snark",len(G),"edges",len(label),
      "largest mixed path",max(sizes))
print("Bits on lexicographically sorted edges","".join(str(label[e]) for e in sorted(label)))
