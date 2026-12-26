"""Explicit lower bound for the ordered 60-vertex piece. Standard library only."""
from pathlib import Path
from BipartiteN import S, W, M, edge, need, idx, N, U

here=Path(__file__).resolve().parent
E=[tuple(map(int,row.split())) for row in (here/"candidate60.txt").read_text("ascii").splitlines()]
G={i:set() for i in range(60)}
for u,v in E:
    need(0<=u<v<60 and v not in G[u])
    G[u].add(v)
    G[v].add(u)
need(len(E)==89 and all(len(G[v])==3-int(v in (0,59))for v in G))
need(all(not G[u]&G[v]for u,v in E))
for removed in E:
    queue=[0]
    seen={0}
    for u in queue:
        for v in G[u]-seen:
            if (min(u,v),max(u,v))==removed:
                continue
            queue.append(v)
            seen.add(v)
    need(len(seen)==60)

# The indicated subgraph on vertices 33 to 59 already obstructs Tait coloring.
used=[set() for _ in G]
def tait(es):
    if not es:
        return True
    u,v=min(es,key=lambda e:3-len(used[e[0]]|used[e[1]]))
    for bit in {0,1,2}-used[u]-used[v]:
        used[u].add(bit)
        used[v].add(bit)
        if tait(es-{(u,v)}):
            return True
        used[u].remove(bit)
        used[v].remove(bit)
    return False
need(not tait({(u,v)for u,v in E if u>=33}))
print("Order 60, 89 edges, ports 0 and 59, bridgeless, triangle-free, non-Tait.")

out=[0]*22
rows=(here/"guards.txt").read_text("ascii").splitlines()
for row in rows:
    i,j,*ids=map(int,row.split())
    need(len(ids)==60 and all(0<=x<len(W)for x in ids))
    words=[W[x]for x in ids]
    need(words[0][2]==i and words[59][2]==j)
    for u,v in E:
        need(edge(words[u][sorted(G[u]).index(v)],words[v][sorted(G[v]).index(u)]))
    for a,b in ((i,j),(S.index((1-S[i][0],3-S[i][1],S[i][2])),
                          S.index((1-S[j][0],3-S[j][1],S[j][2])))):
        for s in idx:
            if edge(s,a):
                out[s]|=M[b]
need(out==[U if i in (0,10,15,21)else N for i in idx])
print("Checked",len(rows),"assignments and their complements.")
print("Exterior pairs certified",sum(x.bit_count() for x in out))
print("The rectangle N x N is contained with N =",N)
