"""Three five-branch tests, two two-port pieces and the universal matching replacement.
Standard library. Run from any directory, without -O.
"""
from itertools import product
from pathlib import Path
import sys
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'recursion'))
from Example import frame,wrap,ext,W,M,S
from Normal import U,N,P,T,Y
from Sharp import C0,O0,D0
from Example import series
from functools import lru_cache

def mask(a,b):
    return sum(1<<i for i,(c,d,h) in enumerate(S)
               if d%3==0 or h>=(a if c==d-1 else b))
def as_set(m):return {i for i in range(22) if m>>i&1}
def image(s):return set().union(*(M[i] for i in s))
def val(s):return sum(1<<i for i in set(s))
def bridge(s,t):return val(image({k for i,j,k in W if s>>i&t>>j&1}))
def star(x):return {(i,j)for i,j,k in W if x>>k&1}
def mul(a,b):
    return {(i,k) for i,j in a for x,k in b if j==x}
edge={(i,j)for i,z in enumerate(M)for j in z}

@lru_cache(None)
def five(x):
    path=mul(star(x),edge)
    r=path
    for _ in range(4):r=mul(r,path)
    return any(i==j for i,j in r)

# H is the 20-vertex graph obtained by filling ports 2 and 3 of F with J.
# The new terminals t,r are adjacent to each other and to positions 0,1.
F0='G?iRIo'
J0='KSX@?gQA?H_Y'
A=ext(frame(C0,2))
B=wrap(frame(F0,4),ext(frame(J0,2)))
assert len(A)==428 and len(B)==426

def adapter(x,R):
    good={(j,v)for i,j in star(x)for u,v in R if u==i}
    return val(image({k for j,v in good for w,z,k in W if w in M[j] and z==v}))

def adapter_graph(first):
    E=[]
    def insert(label,ports,h):
        a=frame(label,ports,True)
        E.extend((i+h,j+h)for i,row in enumerate(a)for j in row if i<j)
    if first:
        insert(C0,2,0)
        t=14
    else:
        insert(F0,4,0);insert(J0,2,8)
        E.extend([(2,8),(3,9)])
        t=20
    E=sorted(E+[(0,t),(1,t+1),(t,t+1)])
    a=[set()for _ in range(t+2)]
    for i,j in E:a[i].add(j);a[j].add(i)
    assert len(set(E))==len(E) and all(len(r)==3-(i>=t)for i,r in enumerate(a))
    for i,j in E:
        assert i<j and not a[i]&a[j]
        V=[0]
        for v in V:
            for w in a[v]:
                if w not in V and {v,w}!={i,j}:V.append(w)
        assert len(V)==t+2
    return ''.join(f'{i} {j}\n' for i,j in E)

def universal():
    label='O[Sg_GA?_A?G?I?H?BG?k'
    a=frame(label,2,True)
    assert len(ext(frame(label,2)))==484 and len(a)==16
    E={(i,j)for j,x in enumerate(a)for i in x if i<j}|{(0,16),(1,17)}
    used=[0]*18
    def rec(es):
        if not es:return True
        i,j=min(es,key=lambda k:(7&~(used[k[0]]|used[k[1]])).bit_count())
        w=7&~(used[i]|used[j])
        for c in (1,2,4):
            if w&c:
                used[i]|=c;used[j]|=c
                if rec(es-{(i,j)}):return True
                used[i]^=c;used[j]^=c
        return False
    assert not rec(E)
    return ''.join(f'{i} {j}\n' for i,j in sorted(E) if j<16)
def check74():
    C,O,D=frame(C0,2),frame(O0,2),frame(D0,3)
    l,r=series(C,O),series(O,C)
    Z=set()
    for x in range(22):
        y=ext(series(series(l,{(b,c)for a,b,c in D if a in M[x]}),r))
        for i,j,k in W:
            if (i,j)in y:Z.update((x,u)for u in M[k])
    assert len(Z)==404 and edge<=Z
    assert Z=={(i,j)for i,j in product(range(22),repeat=2)if T>>i&1 or Y>>j&1}
    print("Order-74 exterior relation: 404 pairs, contains the direct edge in both orientations.")
def main():
    assert mask(2,1)==P and mask(1,2)==N and mask(1,1)==Y
    Z=mask(3,1);Q=U^T
    assert Z==3733425
    for m in (Q,mask(2,2),mask(5,3),mask(3,3)):assert not five(m)
    assert adapter(Z,A)==mask(5,3)==2147841
    assert adapter(mask(1,3),B)==mask(3,3)==3720753
    print('Adapters: 16 vertices 3733425 -> 2147841, 22 vertices 4113981 -> 3720753.')
    for i,s in ((16,adapter_graph(True)),(22,adapter_graph(False)),('full',universal())):
        file=root/f'G{i}.txt'
        assert s==file.read_text('ascii')
    print("Verified both adapter graphs and the 16-vertex non-Tait piece with 484 pairs.")
    assert all(bridge(x,y)==U for x,y in product((Z,N,P),repeat=2))
    assert bridge(Q,Q)==Y
    assert all(star(x)&{(i,j)for i,j in product(as_set(y),as_set(z))}
               for x,y,z in product((Z,N,P,Q),repeat=3))
    assert all(4 in as_set(x) and M[4]<=as_set(x) for x in (P,N,Z))
    offers=set()
    for code in range(2048):
        I={i for i in range(11)if code>>i&1}
        I.update(S.index((1,3-d,h))for b,d,h in (S[i]for i in list(I)))
        offers.add(val(image(I)))
    good=[]
    for x in sorted(offers):
        passed=five(x) and five(adapter(x,A))and five(adapter(x,B))
        if passed:good.append(x)
        assert passed==((x&P)==P or (x&N)==N)
    assert good==sorted([P,N,Y,U])
    print("Checked",len(offers),"distinct symmetric direct images. Three tests pass exactly for",good)
    check74()
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
