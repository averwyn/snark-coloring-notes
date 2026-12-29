"""Independent checks of the two smallest unsaturable exits and the 13-vertex test.
Python 3.10+, standard library. Vertex 0 is the exit in both small examples.
"""
from pathlib import Path
from collections import Counter
from itertools import product
import sys
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'links'))
from Examples import S,W,M,G11,frame,ext,series,check_graph
T={0,21}
Q=set(range(22))-T
U=T|Q
A=set(product(U,repeat=2))
def majority(i):
    b,d,h=S[i]
    return i in Q and b==d-1
def boundary():
    tally=Counter()
    for i,j in A:
        D={k for a,b,k in W if i in M[a]and j in M[b]}
        sat=bool(D&T)
        assert sat==(i in Q and j in Q and S[i][0]==S[j][0])
        if sat: continue
        high={majority(k):0 for k in D if k in Q and S[k][2]>=3}
        equal=S[i][0]==S[j][0]
        goal={}
        if i in T and j in T:goal[not equal]=4
        if (i in T)^(j in T):
            z=i if i in Q else j
            if S[z][2]==4 and (not equal or not majority(z)):
                goal[not equal]=3
        for kind in high:
            high[kind]=max(S[k][2] for k in D&Q if majority(k)==kind)
        assert high==goal
        tally[tuple(high.items())]+=1
    print('Boundary cases (no short, majority 3, minority 3, majority 4, minority 4):',
          *(tally[t]for t in ((),((True,3),),((False,3),),((True,4),),((False,4),))))
def examples():
    for line in (root/'small.txt').read_text('utf-8-sig').splitlines():
        if not line.startswith('Example'):continue
        fields=line.split()
        n=int(fields[2][2:])
        colors=fields[4]
        edges=[tuple(map(int,t.split('-'))) for t in fields[6:fields.index('capacities')]]
        ports=[i for i,z in enumerate(colors) if z in 'PN']
        assert n in (11,13) and colors[0]=='r' and len(colors)==n
        assert all(colors[i]=='P'for i in ports) and fields[-2:]==['4','4']
        assert edges==sorted(set(edges)) and all(u<v<n for u,v in edges)
        adj=[set()for _ in range(n)]
        for u,v in edges:
            adj[u].add(v);adj[v].add(u)
        check_graph(adj,{0,*ports})
        yield n,ports,edges,adj
def direct(n,ports,edges,adj):
    # Bit zero on the free position of the exit, by complementation.
    basis=[0]*n
    for i,(a,b)in enumerate(edges):
        basis[a]|=1<<i;basis[b]|=1<<i
    for i,t in enumerate(ports,len(edges)):basis[t]|=1<<i
    k=len(ports)
    def possibles(d,mixed,word):
        charges={}
        while mixed:
            comp=[min(mixed)]
            for v in comp:
                for u in adj[v]&mixed:
                    if u not in comp:comp.append(u)
            p=len(comp)
            if p>5:return
            deg={v:len(adj[v]&mixed)for v in comp}
            if max(deg.values())>2 or sum(deg.values())!=2*(p-1):return
            inputs=[i for i,t in enumerate(ports)if t in comp]
            if any(deg[ports[i]]==2 for i in inputs):return
            charges[tuple(inputs)]=min(charges.get(tuple(inputs),5),5-p)
            mixed.difference_update(comp)
        for mask in range(1<<k):
            for ids,c in charges.items():
                cost=0
                for i in ids:
                    b=(word>>(len(edges)+i))&1
                    minor=b==2-d[ports[i]]
                    cost+=1+int(minor==((mask>>i)&1))
                if cost>c:break
            else:yield mask
    counts=Counter()
    pos={}
    for word in range(1<<(k+len(edges))):
        d=[(word&x).bit_count()for x in basis]
        if any(d[a]==d[b]for a,b in edges):continue
        mixed={v for v,e in enumerate(d)if e in (1,2)}
        if d[0]!=0 and adj[0]&mixed:continue
        for m in possibles(d,mixed,word):
            counts[m,d[0]]+=1
            if m==0:pos.setdefault(d[0],word)
    assert set(pos)=={1,2} and counts[0,0]==0
    assert all(counts[m,0]>0 for m in range(1,1<<k))
    print('n',n,'ports',ports,'edge strings tested',1<<(k+len(edges)))
    print('Saturated counts in input-mask order:',*[counts[m,0]for m in range(1<<k)])
    for d in (1,2):
        print('All P, exit sum',d,'isolated witnesses',counts[0,d],
              'first',format(pos[d],f'0{k+len(edges)}b')[::-1]+'0')
def label(n,E,ports):
    order=list(ports)+[i for i in range(n) if i not in ports]
    b=''.join(str(int(tuple(sorted((order[x],order[y])))in E))for x in range(n)for y in range(x))
    b+='0'*(-len(b)%6)
    return chr(63+n)+''.join(chr(63+int(b[i:i+6],2))for i in range(0,len(b),6))
def bound(k):
    def B(h):return {i for i in Q if majority(i) or S[i][2]<=h}
    return {(0,0),(21,21)}|set(product(B(0),B(k)))
def tester():
    E=(set(G11)-{(2,9)})|{(2,11),(9,12),(11,12)}
    L=label(13,E,(11,12,10))
    adj=frame(L,3,True)
    check_graph(adj,{0,1,2})
    R=frame(L,3)
    assert len(R)==152
    D0,D1=bound(0),bound(1)
    dist=Counter()
    for i,j in A:
        D={k for a,b,k in R if i in M[a]and j in M[b]}
        h=tuple(max([S[k][2] for k in D&Q if majority(k)==m]+[-1])for m in (True,False))
        sat=bool(D&T)
        assert (not sat)==((i,j)in D1 or (i,j)in {(0,21),(21,0)})
        assert (not sat and max(h)<4)==((i,j)in D1)
        assert (not sat and h[1]<3)==((i,j)in D0)
        assert (not sat and h[0]<3)==(not D)
        if sat:assert min(h)>=3
        if not sat and (i,j)not in D1:assert h==(4,4)
        dist[(sat,*h)]+=1
    assert sum(dist.values())==484
    print('Test graph',L,'retained',len(R),'triples. Pair counts:',sorted(dist.items()))
    C=frame('MSP@@?QCOS@C@Q@D?',2)
    CC=ext(series(C,C))
    assert not D1&CC and len(CC)==284
    assert ext(series(C,series(C,C)))==ext(C)
    assert all((i in T)==(j in T)and (i in T or
               (majority(i) and majority(j) and max(S[i][2],S[j][2])<=3))for i,j in C)
    assert D1&{(i,j)for i in U for j in M[i]}=={(5,7),(20,12)}
    assert not D0&{(i,j)for i in U for j in M[i]}
    print('D1 versus even C series: disjoint. D1 versus a direct edge: (5,7), (20,12).')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Keep assertions enabled')
    boundary()
    assert [n for n,*_ in examples()]==[11,13]
    for item in examples():direct(*item)
    tester()
    print('All independent checks passed.')
