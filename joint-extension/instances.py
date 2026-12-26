"""Two concrete tests for the subtree and isolated cases in Theorem 10."""
import sys
from itertools import combinations
from pathlib import Path
from ports import A, E, fast, enumerate_bits, need
from examples import edge, shift
here=Path(__file__).resolve().parent

def inspect(n,labels):
    adj=[set()for _ in range(n)]
    for (i,j),b in labels.items():
        need(0<=i<j<n and b in (0,1))
        adj[i].add(j)
        adj[j].add(i)
    need(all(len(x)==3 for x in adj))
    d=[sum(labels[edge(i,j)]for j in x)for i,x in enumerate(adj)]
    need(all(d[i]!=d[j] and not adj[i]&adj[j] for i,j in labels))
    # Test all pairs of deleted edges without assuming the splicing lemma.
    for e,f in combinations(labels,2):
        q=[0]
        found={0}
        for u in q:
            for v in adj[u]-found:
                if edge(u,v) not in (e,f):
                    q.append(v)
                    found.add(v)
        need(len(q)==n)
    longest=0
    unvisited={i for i in range(n)if d[i] in (1,2)}
    while unvisited:
        q=[unvisited.pop()]
        m=0
        for v in q:
            t={j for j in adj[v] if d[j] in (1,2)}
            need(len(t)<=2)
            q.extend(t&unvisited)
            unvisited-=t
            m+=len(t)
        need(m==2*(len(q)-1) and len(q)<=5)
        longest=max(longest,len(q))
    print("G"+str(n),"edges",len(labels),"all two-edge deletions connected, longest mixed path",longest)
    data="# Vertices numbered from zero. Each line gives u v bit.\n"
    data+="".join(f"{u} {v} {labels[u,v]}\n" for u,v in sorted(labels))
    file=here/f"G{n}.txt"
    if "--emit" in sys.argv:file.write_bytes(data.encode("ascii"))
    need(file.read_text("ascii")==data)

def inner(s,offset=0):
    need(len(s)==18)
    return shift(dict(zip(E,map(int,s))),offset)

def main():
    sig=fast()
    full=enumerate_bits(A,E)
    # A single expansion in K3,3. The unexpanded A,B have orders 2,3.
    labels=inner(sig[2,(1,1,1),2][1])
    labels.update({(i,15+i):1 for i in range(3)})
    labels.update({(i,j):0 for i in (13,14) for j in (15,16,17)})
    inspect(18,labels)
    # A path of four expansions. Vertex 55 is saturated, 52..54 mixed.
    # The root uses the first port against a mixed exterior of sum two.
    labels=inner(sig[0,(1,1,0),1][1])
    for i,b in enumerate([(0,0,1),(0,0,1),(0,1,1)],1):
        labels.update(inner(full[1,sum(x<<j for j,x in enumerate(b))][1],13*i))
    labels.update({(2,13):0,(14,26):0,(27,39):0})
    labels.update({(0,52):1,(1,53):1,(15,54):1,(28,53):1,(40,52):1,(41,54):1})
    labels.update({(i,55):0 for i in (52,53,54)})
    inspect(56,labels)

if __name__=="__main__":main()
