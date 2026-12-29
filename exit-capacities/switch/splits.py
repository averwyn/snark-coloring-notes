"""Check the local tables and the internal-exit obstruction by direct bits.
Python 3.10+. No libraries or data files are needed.
"""
from itertools import product
from functools import lru_cache
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from phase import graph, edges, C, adjacency

def vectors(m):
    return product((0,1),repeat=m)

def xor(x,y):
    return tuple(a^b for a,b in zip(x,y))

def classes(k,inputs):
    """inputs in path order. The path has at most one port per endpoint."""
    n=len(inputs)
    if k==1:return 'A' if n else 'W'
    if k==2:
        return 'O' if not n else 'E' if inputs=='PP' else 'A'
    if k==3:
        if n==0:return 'W'
        if n==1:return 'U'
        return {'PP':'X','PN':'E','NP':'E','NN':'W'}[inputs]
    if k==4:
        return {'':'W','P':'E','N':'W'}.get(inputs,'X')
    if k==5:return 'X' if n else 'W'
    raise ValueError(k)

def inside(c,z):
    w=sum(z)
    return {'A':True, 'E':w in (0,len(z)), 'W':w in (1,len(z)-1),
            'O':w%2==1, 'U':w%2==1 or w in (0,4), 'X':False}[c]

def splits(c,z):
    m=len(z)
    pos=set(range(m))
    if c=='A':
        yield [{i} for i in range(m)]
    if c=='E':
        yield [pos]
    if c=='W':
        e=z.index(int(sum(z)==1))
        for i in pos-{e}:
            yield [{e,i},pos-{e,i}]
    if c=='O' or (c=='U' and sum(z)%2):
        for i in range(1,4):
            yield [{0,i},pos-{0,i}]
    if c=='U':
        if sum(z)%2:
            choices=[z.index(int(sum(z)==1))]
        else:
            choices=range(4)
        for i in choices:yield [{i},pos-{i}]

def vectors_for_groups(m,groups):
    for val in vectors(len(groups)):
        w=[None]*m
        for g,b in zip(groups,val):
            for i in g:w[i]=b
        assert None not in w
        yield tuple(w)

@lru_cache(None)
def by_bits(k,first,last):
    """Map the ordinary corrected contacts to (first sum, total input charge).
    If k=1 there may be at most one input. On an arm the very first ordinary
    position is reserved for the edge to the exit.
    """
    flags=[None]*k
    if first:flags[0]=first
    if last:
        assert not flags[-1]
        flags[-1]=last
    out={}
    for edges in vectors(k-1):
        for side in vectors(k+2):
            d=[]; z=[]; cost=0
            p=0
            for i,f in enumerate(flags):
                sides=3-int(i>0)-int(i+1<k)
                w=side[p:p+sides]
                p+=sides
                t=sum(w)+(edges[i-1] if i>0 else 0)+(edges[i] if i+1<k else 0)
                if t not in (1,2) or (i>0 and t==d[-1]):break
                d.append(t)
                if f:
                    minor=w[-1]!=t-1
                    cost+=1+int(minor!=(f=='P'))
                    w=w[:-1]
                z.extend(x^(i%2)for x in w)
            if len(d)==k and k+cost<=5:
                out.setdefault(tuple(z),set()).add((d[0],cost))
    return out

def check_paths():
    cases=words=changes=0
    for k,a,b in product(range(1,6),('','P','N'),('','P','N')):
        if k==1 and a and b:continue
        c=classes(k,a+b)
        m=k+2-len(a+b)
        actual=by_bits(k,a,b)
        assert set(actual)=={z for z in vectors(m)if inside(c,z)}
        cases+=1
        for z in actual:
            words+=1
            all_changes={w for p in splits(c,z)for w in vectors_for_groups(m,p)}
            target={xor(z,y)for y in actual}
            assert all_changes==target
            changes+=len(target)
    print('Ordinary paths:',cases,'oriented input cases,',words,'corrected words,',changes,'ordered transitions.')

def partitions(n):
    def rec(i,L):
        if i==n:
            yield L
            return
        for j in range(len(L)):yield from rec(i+1,L[:j]+[L[j]|{i}]+L[j+1:])
        yield from rec(i+1,L+[{i}])
    yield from rec(0,[])

def mono(z):
    return len(set(z))==1

def locked_formula(p,q,z,y,L):
    # Arguments are the two corrected ordinary words, without the exit edges.
    m=len(z)
    if (p,q)==(2,1):
        return any({m,m+1}<=g for g in L) and all(len(g&set(range(m+1)))%2==0 for g in L)
    if (p,q)==(2,2):
        return all(len(g)%2==0 for g in L)
    assert (p,q)==(3,1)
    # Enumerate the quotient variable values on at most six disjoint groups.
    for t in vectors_for_groups(len(z)+len(y),L):
        a,b=xor(z,t[:m]),xor(y,t[m:])
        if sum(a)==2:continue
        first=(1-a[0] if mono(a) else int(sum(a)==3))
        if not mono(b) or first!=b[0]:return False
    return True

def max_dimension(z,y,sat):
    """Maximal dimension of a switch subspace containing the constant bits
    and having no saturation option for any setting."""
    n=len(z)+len(y)
    bad={sum(v<<j for j,v in enumerate(t))for t in vectors(n)if xor(z+y,t)not in sat}
    subspaces={frozenset({0,(1<<n)-1})}
    k=1
    while True:
        next_spaces=set()
        for h in subspaces:
            for v in bad-h:
                coset={x^v for x in h}
                if coset<=bad:next_spaces.add(frozenset(h|coset))
        if not next_spaces:return k
        subspaces=next_spaces
        k+=1

def check_arms():
    counts=Counter()
    tested=failures=locked=0
    maxgroups=Counter()
    for p,q in product(range(1,4),repeat=2):
        if p+q>4:continue
        for left,right in product(('','P','N'),repeat=2):
            # Order away from r. A port is possible only at the far endpoint.
            A=by_bits(p,'',left)
            B=by_bits(q,'',right)
            sat={a[1:]+b[1:]for a,b in product(A,B)if a[0]==b[0]}
            wrong=set()
            for a,b in product(A,B):
                w=a[1:]+b[1:]
                if w in sat:continue
                for d,h in A[a]:
                    for e,k in B[b]:
                        if 1+p+q+h+k>5:continue
                        for bit in (0,1):
                            r=a[0]+b[0]+bit
                            if r not in (1,2) or r in (d,e):continue
                            assert not (left or right)
                            assert a[0]!=b[0] and r-1==bit
                            if a[0]!=bit:wrong.add((a[1:],b[1:]))
            for z,y in sorted(wrong):
                assert (p,q) in ((2,1),(2,2),(3,1))
                assert sum(z)in (1,len(z)-1) and mono(y)
                assert max_dimension(z,y,sat)=={(2,1):3,(2,2):5,(3,1):3}[p,q]
                tested+=1
                for L in partitions(len(z)+len(y)):
                    failures+=1
                    bad=all(xor(z+y,t)not in sat for t in vectors_for_groups(len(z)+len(y),L))
                    assert bad==locked_formula(p,q,z,y,L)
                    if bad:
                        locked+=1
                        counts[p,q]+=1
                        maxgroups[p,q]=max(maxgroups[p,q],len(L))
    assert maxgroups=={(2,1):2,(2,2):3,(3,1):3}
    print('Arms:',tested,'oriented obstructions,',failures,'partitions including repetitions,',locked,'locked.')
    print('Locked counts by lengths:',sorted(counts.items()))
    print('Largest number of groups in a locked partition:',sorted(maxgroups.items()))
    print('Maximum dimensions of bad switch subspaces:',[3,5,3])

def rank(vectors):
    basis={}
    for x in vectors:
        while x:
            h=x.bit_length()
            if h not in basis:
                basis[h]=x
                break
            x^=basis[h]
    return len(basis)

def check_example(E,bits,t,r):
    n=r+1
    G=adjacency(n,E,{t,r})
    assert len(bits)==len(E)+2
    d=[0]*n
    for (i,j),b in zip(E,bits):
        d[i]+=int(b)
        d[j]+=int(b)
    d[t]+=int(bits[-2])
    d[r]+=int(bits[-1])
    S={i for i in range(n)if d[i]not in (1,2)}
    assert all(d[i]!=d[j]for i,j in E)
    assert t in S and r not in S and G[r]<=S and len({d[i]for i in G[r]})==1
    H=[]
    L=[]
    q=sum(1<<i for i in G[r])
    others=set(range(n))-S-{r}
    while others:
        p=[next(i for i in others if len(G[i]&others)<=1)]
        others.remove(p[0])
        while a:=G[p[-1]]&others:
            assert len(a)==1
            p.append(a.pop())
            others.remove(p[-1])
        assert len(p)<=5 and all(len(G[i]-S)==(len(p)>1)+(0<j<len(p)-1)
                                 for j,i in enumerate(p))
        c=classes(len(p),'')
        positions=[(u,h%2)for h,i in enumerate(p)for u in sorted(G[i]&S)]
        rows=[1<<i for i,_ in positions]
        z=tuple(int(d[i]==3)^s for i,s in positions)
        assert inside(c,z)
        if n==74:
            w=tuple(int(i in (0,11,12))for i,s in positions)
            assert inside(c,xor(z,w))
        if c=='W':
            L.append((len(rows)-2-int(len(rows)%2==0),[v^rows[0]for v in rows[1:]]))
        else:assert c=='O'
        if len(rows)%2==0:
            m=0
            for i in rows:m^=i
            H.append(m)
    def deficit(extra):
        m=0
        for chosen in vectors(len(L)):
            vals=H+extra
            cost=0
            for use,(h,B) in zip(chosen,L):
                if use:
                    vals+=B
                    cost+=h
            m=max(m,cost-rank(vals)+rank(H+extra))
        return m
    a=rank(H)
    b=rank(H+[q])-a
    d0,dx=deficit([]),deficit([q])
    v=(len(S),len(L),a,b,d0,dx,b+d0-dx)
    assert v=={60:(24,3,14,0,1,1,0),74:(29,6,16,1,4,4,1)}[n]
    if n==74:assert len(G[r]&{0,11,12})==1
    print('Order',n,'saturated, flexible, mandatory rank, b, deficits, lower bound:',*v)

def check_rank():
    O='OqG___GA?H?a?g?a?IOAI'
    D='LqGO_WI@?C_H?L'
    E=edges(C)+edges(O,14)+edges(D,30)+edges(O,43)+edges(C,59)
    E=sorted(E+[(1,14),(15,31),(32,43),(44,59),(60,73),(0,73)])
    check_example(graph(0),'0010101100001011110001101100010011001111001000100110010011111110010001101100110000110110001',0,59)
    check_example(E,'0000001001011011111111010001010111001000011010110010010100110111000110011011001100001101111000011001101011100011',30,73)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    check_paths()
    check_arms()
    check_rank()
    print('All checks passed.')
