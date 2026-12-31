# SPDX-License-Identifier: MIT
"""Independent finite-transfer proof for four boundary positions. Standard library."""
from itertools import product
from collections import Counter
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Run without -O")

# Position codes are 2*bit + forbidden sum. The least significant digit is
# the first entry in the four-position word, even in the binary masks.
Q = tuple((b, b + i) for b in (0,1) for i in range(3))
B = tuple(b for b,h in Q)
H = tuple(h for b,h in Q)
words = tuple(product(range(6), repeat=4))
def num(q):
    a,b,c,d = q
    return a + 6*b + 36*c + 216*d
def mask(seq):
    val=0
    for q in seq:
        val |= 1 << num(q)
    return val
def bitsets(n):
    return product(range(2), repeat=n)
def bits(x):
    while x:
        v=x&-x
        yield v.bit_length()-1
        x-=v
def perms(q):
    a,b,c,d=q
    for i,j in ((a,b),(b,a)):
        for u,v in ((c,d),(d,c)):
            yield i,j,u,v
            yield u,v,i,j

# Reordering the contacts in each class and interchanging the classes.
RENAME=list(zip(*(map(num,perms(q)) for q in sorted(words,key=num))))
@lru_cache(None)
def forms(U):
    where=tuple(bits(U))
    return tuple(sorted({sum(1 << row[i] for i in where) for row in RENAME}))
def code(U):
    return forms(U)[0]

def truth(k,edges):
    # Vertex numbers x0..x(k-1), y0..y(k-1). The first two of each have positions.
    T=(0,1,k,k+1)
    assert all(sum(i in e for e in edges)+(i in T)==3 for i in range(2*k))
    table=0
    for w in bitsets(len(edges)):
        deg=[0]*(2*k)
        for e,(i,j) in zip(w,edges):
            deg[i]+=e;deg[j]+=e
        for t in bitsets(4):
            d=deg.copy()
            for i,c in zip(T,t):
                d[i]+=c
            if any(d[i]==d[j] for i,j in edges):continue
            opts=[[a for a in range(6) if B[a]==c and H[a]!=d[i]] for i,c in zip(T,t)]
            table |= mask(product(*opts))
    return table

C = truth(2,[(i,2+j) for i in range(2) for j in range(2)])
K = truth(3,[(i,3+j) for i in range(3) for j in range(3) if i!=j or i==2])
assert (C.bit_count(),K.bit_count()) == (566,820)
assert len(forms(C))==1 and len(forms(K))==2
def reduction(U):
    if C & U == C:return "C"
    if any(z & U == z for z in forms(K)):return "K"
    return ""

def ordinary(q,k):
    # Enumerate the choice of zero or one center, and both target assignments.
    for r in range(2):
        target=(r,r,1-r,1-r)
        for center in (-1,0,1,2,3):
            if (sum(B[s] for s in q) + k + (center>=0))%2:continue
            pins=[]
            for i,state in enumerate(q):
                c,h=Q[state]
                if i==center:
                    if c==target[i] or 3*c==h:break
                elif h%2==target[i]:
                    ok=[v for v in (0,1) if c==target[i] and c+2*v!=h]
                    if len(ok)!=1:break
                    pins.append(ok[0])
            else:
                if center<0 and len(pins)<=3:return True
                if center>=0 and (not pins or pins==[1-B[q[center]]]):return True
    return False

def extra():
    # The second local assignment in the proof of 0333.
    # Ordered z,r,s,p,q. The external inputs at z,s are 1,1.
    L=((0,1),(1,3),(1,4),(2,3),(2,4))
    d=[1,0,1,0,0]
    for (a,b),w in zip(L,[1,0,1,0,1]):
        d[a]+=w;d[b]+=w
    for v,w in zip([0,3,4],[1,0,1]):d[v]+=w
    assert d==[3,2,2,0,3] and all(d[i]!=d[j] for i,j in L)
    assert d[0]!=1 and d[2]!=1
    return mask([w for v in perms((0,3,3,3)) for w in (v,tuple(5-i for i in v))])

def cores():
    E,O=[mask(q for q in words if ordinary(q,k)) for k in (0,1)]
    assert (E.bit_count(),O.bit_count())==(890,834)
    E |= extra()
    assert E.bit_count()==898 and len(forms(E))==len(forms(O))==1
    return E,O


def unary_rules():
    # For each pair of old request codes construct its possible new pair.
    # A changes slots 0,2. At the new X the input from the old piece
    # is its Y wire. At the new Y it is the old X wire.
    # B changes slots 0,1. The 4-bit array is in row-major order from
    # the two new X contacts to the two Y connectors.
    A=[set() for _ in range(36)]
    T=[set() for _ in range(36)]
    for i,j in product(range(6),repeat=2):
        for e,f,g in bitsets(3):
            x=B[i]+f+g
            y=B[j]+e+g
            if x!=H[i] and y!=H[j] and x!=y:
                A[(2*e+y)+6*(2*f+x)].add(i+6*j)
        for e,f,a,b,c,d in bitsets(6):
            x=B[i]+a+b;y=B[j]+c+d
            m=e+a+c;n=f+b+d
            if x==H[i] or y==H[j] or m in (x,y) or n in (x,y):continue
            T[(2*e+m)+6*(2*f+n)].add(i+6*j)
    for op,L in [('A',A),('B',T)]:
        rows=[]
        for s in range(1296):
            a,b,c,d=(s//(6**i)%6 for i in range(4))
            if op=='A':
                rows.append(mask((u%6,b,u//6,d) for u in L[a+6*c]))
            else:
                rows.append(mask((u%6,u//6,c,d) for u in L[a+6*b]))
        yield op,rows

def extend(U,table):
    res=0
    for index in bits(U):
        res |= table[index]
    return res

def binary_rules():
    # Join two four-position pieces. The first three positions go to
    # p,q,z. On one side the two added contacts are x,z, opposite p,q.
    # x is adjacent to p and q. The fourth position on each input survives.
    options={}
    for i,j in product(range(6),repeat=2):
        for xp,xq,pl,ql,zl,pr,qr,zr in bitsets(8):
            x=B[i]+xp+xq
            z=B[j]+zl+zr
            p=xp+pl+pr
            q=xq+ql+qr
            if x==H[i] or z==H[j] or x in (p,q):continue
            l=(2*pl+p)+6*(2*ql+q)+36*(2*zl+z)
            r=(2*pr+p)+6*(2*qr+q)+36*(2*zr+z)
            options[l,r]=options.get((l,r),0) | (1 << (i+6*j))
    return [(l,r,v) for (l,r),v in options.items()]

# Six possible fourth requests as six bits for every initial triple.
@lru_cache(None)
def last(U):
    out=[0]*216
    for j in bits(U):
        out[j%216]|=1 << (j//216)
    return out
@lru_cache(None)
def expandlast(m):
    return sum(1 << (36*j) for j in bits(m))
@lru_cache(None)
def expandlast2(m):
    return sum(1 << (216*j) for j in bits(m))
def join(L,R,rules):
    a,b=last(L),last(R)
    out=0
    for i,j,q in rules:
        if a[i] and b[j]:
            # Products form disjoint copies of the 36-bit mask q for this pair.
            out |= q*expandlast(a[i])*expandlast2(b[j])
    return out

def verify():
    E,O=cores()
    print('request counts C K E O',*[s.bit_count() for s in (C,K,E,O)])
    # We retain all operation histories even if their attainable sets agree.
    # Rules act from inner to outer, words are written outermost operation first.
    candidates={('C',code(C)),('K',code(K)),('E',E),('O',O)}
    histories=set(candidates)
    tables=list(unary_rules())
    for level in range(1,5):
        counter=Counter()
        children=set()
        for name,s in sorted(candidates):
            for form in forms(s):
                for op,table in tables:
                    t=extend(form,table)
                    result=reduction(t)
                    if name=='C' and op=='A':
                        assert code(t)==code(K)
                        counter['K at order six']+=1
                    elif result:
                        counter[result]+=1
                    else:
                        counter['retained']+=1
                        children.add((op+name,code(t)))
        print('step',level,dict(sorted(counter.items())),dict(sorted(Counter(w for w,s in children).items())))
        histories.update(children)
        candidates=children
    assert not candidates
    assert all(2*w.count('A')+4*w.count('B')<=8 for w,s in histories)
    assert {w for w,s in histories if w[-1] in 'CK'}=={'C','K','BK'}
    signatures=sorted({f for _,s in histories for f in forms(s)})
    print('histories',len(histories),'ordered signatures',len(signatures))
    tally=Counter()
    rules=binary_rules()
    for l,r in product(signatures,repeat=2):
        answer=reduction(join(l,r,rules))
        assert answer!=''
        tally[answer]+=1
    print('two-piece joins',sum(tally.values()),dict(sorted(tally.items())))
    print('all transfer checks passed')

if __name__=='__main__':verify()

