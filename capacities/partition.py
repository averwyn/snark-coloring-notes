"""Find the sufficient vertex partition in Section 4 by a 2-SAT reduction.

Input: lines "u v k", one per edge of a simple cubic core numbered from 0;
k is the one-based number of the exterior relation in the u to v order.
Type 0 denotes a bare edge. Failure concerns only this sufficient condition.
"""
from itertools import product
from pathlib import Path
from sys import argv
from paths.check import load, transpose, minimal, states

M=load(Path(__file__).with_name('profiles.txt'))
X=[m for i,m in M.items() if i not in (20,72,110,131)]
D=minimal(m[0]for m in X)
def bare(i,j):
    b,d,a=states[i]
    c,f,h=states[j]
    return b==c and d!=f and (d%3==0 or f%3==0 or a+h>=5)
M[0]=tuple(sum(1<<j for j in range(22)if bare(i,j))for i in range(22))

def cross(r):
    return all(any(not d&~r[x]for d in D)for x in (1,15))

def types(r):
    # 0 is B, 1 is Y.
    ok=set()
    if any(all(not x&~y for x,y in zip(m,r)) for m in X):ok.add((0,0))
    def two(a,b):return (r[a]>>b)&(r[b]>>a)&1
    if two(1,15) and ((two(1,1) and two(15,15))or(two(0,1)and two(0,15))):
        ok.add((1,1))
    if cross(r):ok.add((1,0))
    if cross(transpose(r)):ok.add((0,1))
    return ok
T={k:types(m)for k,m in M.items()}

def partition(edges):
    if not edges or min(min(a,b) for a,b,k in edges)!=0:
        raise ValueError('number the core from zero')
    n=max(max(a,b) for a,b,k in edges)+1
    if n*3!=len(edges)*2:raise ValueError('expected cubic core')
    degree=[0]*n
    seen=set()
    g=[[]for _ in range(2*n)]
    h=[[]for _ in g]
    def arrow(v,w):
        g[v].append(w)
        h[w].append(v)
    for a,b,k in edges:
        key=min(a,b),max(a,b)
        if a==b or key in seen or k not in T:raise ValueError('invalid edge')
        seen.add(key)
        degree[a]+=1
        degree[b]+=1
        for i,j in product(range(2),repeat=2):
            if (i,j)not in T[k]:
                arrow(2*a+i,2*b+1-j)
                arrow(2*b+j,2*a+1-i)
    if set(degree)!={3}:raise ValueError('expected degree three')
    # Kosaraju, with an explicit stack to avoid a recursion limit.
    def dfs(v,G,marked):
        stack=[v]
        while stack:
            u=stack.pop()
            if u<0:
                yield ~u
            elif u not in marked:
                marked.add(u)
                stack.append(~u)
                stack.extend(G[u])
    finished=[]
    seen=set()
    for v in range(2*n):finished.extend(dfs(v,g,seen))
    seen.clear()
    c={}
    for j,v in enumerate(reversed(finished)):
        for w in dfs(v,h,seen):c[w]=j
    if any(c[2*v]==c[2*v+1] for v in range(n)):return None
    side=[int(c[2*v+1]>c[2*v])for v in range(n)]
    if not all((side[a],side[b]) in T[k]for a,b,k in edges):
        raise ValueError('inconsistent partition')
    return side

def test():
    def need(x):
        if not x:raise ValueError('partition check failed')
    for k,m in M.items():need(types(transpose(m))=={(j,i)for i,j in T[k]})
    need(T[110]=={(1,1)} and T[25]=={(0,0)})
    need(sum((1,0)in T[i] for i in range(1,132))==62)
    need(sum({(1,0),(0,1)}<=T[i] for i in range(1,132))==23)
    print('Checked 62 oriented and 23 bidirectional crossing rows.')
    # A triangular prism with one triangle forced to each side.
    blocks=[(a+i,a+(i+1)%3,k)for a,k in [(0,110),(3,25)]for i in range(3)]
    alt=next(k for k in M if (1,0)in T[k])
    sides=partition(blocks+[(i,i+3,alt)for i in range(3)])
    need(sides==[1,1,1,0,0,0])
    need(partition(blocks+[(i,i+3,110)for i in range(3)])is None)
    # Exhaust all pairs of row labels on a fixed K4 with two edge classes.
    from itertools import combinations
    e=list(combinations(range(4),2))
    for x,y in product(range(132),repeat=2):
        graph=[(i,j,x if i==0 else y)for i,j in e]
        expect=any(all((s[i],s[j])in T[k]for i,j,k in graph)for s in product(range(2),repeat=4))
        need((partition(graph)is not None)==expect)
    print('Checked two prism instances and 17424 two-class K4 inputs.')
if __name__=='__main__':
    if len(argv)==1:test()
    else:
        edges=[tuple(map(int,s.split()))for s in Path(argv[1]).read_text('ascii').splitlines() if s.strip()]
        result=partition(edges)
        if result is None: print('No partition for this criterion. P5 undecided by this test.')
        else:print('Y vertices:',*[v for v,b in enumerate(result)if b])
