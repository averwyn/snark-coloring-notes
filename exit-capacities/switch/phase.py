"""Macroscopic changes between optimal exit witnesses. Python 3.10+, no packages.

The check enumerates the two small graphs directly. Repeated parts are then
handled by exact products of finite relations on words. No SAT solver is used.
"""
from itertools import product
from collections import deque

C = "MSP@@?QCOS@C@Q@D?"
F = "G?iRIo"
S = [(b,d,h) for b in (0,1) for d in (b,b+1,b+2)
     for h in range(5 if d in (1,2) else 1)]
T = {0,21}
Q = set(range(22))-T
P = {i for i,(b,d,h) in enumerate(S) if i in T or h >= 1+int(b==d-1)}
N = {i for i,(b,d,h) in enumerate(S) if i in T or h >= 2-int(b==d-1)}
M = [{j for j,(c,e,k) in enumerate(S) if b==c and d!=e
      and (i in T or j in T or h+k>=5)} for i,(b,d,h) in enumerate(S)]
edge = {(i,k) for i,row in enumerate(M) for k in row}
W = [(i,j,k) for i,(a,d,x) in enumerate(S)
     for j,(b,e,y) in enumerate(S) for k,(c,f,z) in enumerate(S)
     if d==e==f==a+b+c and (i in T or (x+y+z==4 and min(x,y,z)==0))]
assert len(S)==22 and len(W)==74
assert sum(1<<i for i in P)==3995577 and sum(1<<i for i in N)==4122429

def edges(label,offset=0):
    n=ord(label[0])-63
    bits=iter(''.join(f'{ord(c)-63:06b}' for c in label[1:]))
    return [(offset+i,offset+j) for j in range(n) for i in range(j) if next(bits)=='1']

def graph(j):
    """Keep the vertex names of H0 and append 2j copies after the one at 43."""
    assert j>=0
    base=edges(C,1)+edges(C,15)+[(2,15),(1,29),(16,30),(0,29),(0,30),
           (29,31),(30,32),(31,32),(31,35),(32,36)]+edges(F,33)
    offsets=[43]+[60+14*i for i in range(2*j)]
    parts=[e for s in offsets for e in edges(C,s)]
    chain=[(a+1,b) for a,b in zip(offsets,offsets[1:])]
    outer=[(33,57),(34,58),(41,57),(42,58),(41,42),
           (41,43),(42,offsets[-1]+1),(57,59),(58,59)]
    return sorted(tuple(sorted(e))for e in base+outer+parts+chain)

def distances(A,root,missing=frozenset()):
    queue=deque([root])
    dist={root:0}
    while queue:
        i=queue.popleft()
        for j in A[i]:
            if j not in dist and {i,j}!=missing:
                dist[j]=dist[i]+1
                queue.append(j)
    return dist

def adjacency(n,E,ports,check_bridges=True):
    A=[set() for i in range(n)]
    for i,j in E:
        assert 0<=i<j<n and j not in A[i] and not A[i]&A[j]
        A[i].add(j)
        A[j].add(i)
    assert all(len(A[i])==3-int(i in ports) for i in range(n))
    assert len(distances(A,0))==n
    if check_bridges:
        for e in E:
            assert len(distances(A,0,set(e)))==n
    return A

def frame(label,t):
    """Return attainable maximal terminal tuples and all feasible bit words."""
    n=ord(label[0])-63
    E=edges(label)
    A=adjacency(n,E,set(range(t)),check_bridges=(label==C))
    cols=[sorted(A[i])+([-1] if i<t else []) for i in range(n)]
    out=set()
    words=set()
    sums={}
    values={}
    def record():
        mixed={i for i in range(n)if sums[i]in (1,2)}
        adj={i:A[i]&mixed for i in mixed}
        if any(len(b)>2 for b in adj.values()):return
        todo=mixed.copy()
        capacities=[(0,)*t]
        while todo:
            start=min(todo)
            comp={start}
            q=[start]
            for i in q:
                for j in adj[i]-comp:
                    comp.add(j)
                    q.append(j)
            p=len(comp)
            if p>5 or sum(len(adj[i]) for i in comp)!=2*(p-1):return
            todo-=comp
            ends=sorted(i for i in comp if i<t and len(adj[i])<2)
            if ends:
                assert len(ends)<=2
                allocations=([(5-p,)] if len(ends)==1 else
                             [(s,5-p-s)for s in range(6-p)])
                new=[]
                for cap,h in product(capacities,allocations):
                    cand=list(cap)
                    for a,b in zip(ends,h):cand[a]=b
                    new.append(tuple(cand))
                capacities=new
        for cap in capacities:
            out.add(tuple(S.index((values[i][-1],sums[i],cap[i])) for i in range(t)))
        words.add((int(0 in mixed),sum(1<<i for i in mixed),
                   sum(values[i][j]<<k for k,(i,j) in enumerate(E)),
                   tuple(values[i][-1]for i in range(t))))
    def visit(left):
        if not left:
            record()
            return
        v=max(left,key=lambda i:(len(A[i]-left),-i))
        for w in product((0,1),repeat=3):
            d=sum(w)
            val=dict(zip(cols[v],w))
            if all(sums[u]!=d and values[u][v]==val[u]for u in A[v]-left):
                sums[v]=d
                values[v]=val
                visit(left-{v})
                del values[v],sums[v]
    visit(set(range(n)))
    return out,words

def series(D,E):
    return {(i,j) for i,k in D for h,j in E if h in M[k]}

def exterior(D):
    return {(x,y)for i,j in D for x in M[i]for y in M[j]}

def parallel(R,V):
    return {(k,f) for i,j,k in W for x,y,f in W if (i,x)in R and (j,y)in V}

def main():
    if not __debug__:raise RuntimeError('Enable assertions.')
    for j in range(5):
        A=adjacency(60+28*j,graph(j),{0,59})
        s=43 if j==0 else 60+14*(j-1)
        dist=distances(A,59)
        assert dist[s]==dist[s+1]==6*j+3
    assert distances(adjacency(14,edges(C),{0,1}),0)[1]==5
    print('C distance 5. Order, ports, simplicity, no triangles, no bridges and distances checked for j=0..4.')
    D,records=frame(C,2)
    G,_=frame(F,4)
    assert (len(D),len(G))==(12,72)
    print('C maximal tuples',len(D),'F maximal tuples',len(G))
    for i,j in D:
        if i in T or j in T:assert i in T and j in T
        else:assert i in {2,4,17,19} and j in {2,4,17,19} and S[i][2]+S[j][2]==4
    R=[{(i,j)for i,j in D if int(i in Q)==z}for z in (0,1)]
    assert R[0]==set(product(T,repeat=2)) and len(R[1])==8
    B=[{b for a,m,b,x in records if a==z}for z in (0,1)]
    H=[{m for a,m,b,x in records if a==z}for z in (0,1)]
    assert list(map(len,B))==[8,32] and list(map(len,H))==[2,8]
    assert all((m&3)==3*a for a,m,b,x in records)
    diffs=[min((i^j).bit_count()for i in L for j in R2)for L,R2 in (H,B)]
    assert diffs==[7,5]
    print('C internal bit strings',list(map(len,B)),'mixed masks',list(map(len,H)),
          'minimum distances (vertices, edges)',diffs)
    chain=series(D,D)
    singleton={(i,j)for i,j,k in W if k in P}
    a=parallel(exterior(singleton),exterior(chain))
    b=parallel(exterior(a),edge)
    eb=exterior(b)
    f={(x,y)for x,y,u,v in G if (u,v)in eb}
    assert list(map(len,[chain,a,b,f]))==[16,172,60,22]
    print('Fixed relations (chain, a, b, f)',*[len(x)for x in (chain,a,b,f)])
    expected=[{1,2,6,7,8,9,10},{1,2,3,4}]
    offer=set()
    for phase,start in enumerate(R):
        # Adding two more copies on the right is a finite fixed-point test.
        step=series(series(start,D),D)
        assert series(series(step,D),D)==step
        for label,X in [('j=0',start),('j>=1',step)]:
            ext=exterior(X)
            o=parallel(ext,edge)
            g=parallel(exterior(f),exterior(o))
            Y=exterior(g)
            inner={k for i,j,k in W if (i,j)in Y}
            k0={k for k in inner if S[k][0]==0}
            assert k0==expected[phase] and not inner&T
            assert inner==k0|{S.index((1,3-S[i][1],S[i][2])) for i in k0}
            offer.update(j for k in inner for j in M[k])
            print('Phase',phase,label,'relation sizes',len(ext),len(o),len(g),len(Y),
                  'bit-zero exit',sorted(k0))
    assert offer==N
    print('The two phases together offer exactly N. All checks passed.')

if __name__=='__main__':main()
