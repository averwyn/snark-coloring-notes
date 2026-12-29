"""Independent checks of local word claims in Bipartite.md. Requires Python 3.10+."""
from itertools import product
bits=(0,1)
marks='PN'
S=[(a,d,h) for a in bits for d in range(a,a+3) for h in range(5 if d%3 else 1)]
W=[(i,j,k) for i,(b,d,p) in enumerate(S)
           for j,(c,e,q) in enumerate(S)
           for k,(f,g,t) in enumerate(S)
           if d==e==g==b+c+f and (d%3==0 or p+q+t==4 and min(p,q,t)==0)]
Q=[z for z in W if S[z[0]][1] in (1,2)]
def edge(i,j):
    b,d,h=S[i];c,e,k=S[j]
    return b==c and d!=e and (d*e%3==0 or h+k>=5)
def sat(t):return 21*t
def accepts(i,tag):
    b,d,h=S[i]
    return d in (0,3) or h>=1+int((b==d-1)==(tag=='P'))
def pos(i,target):
    return accepts(i,target) if target in ('P','N') else edge(i,sat(target))
def pair(a,b):
    return {i for i,j,k in Q if pos(j,a) and pos(k,b)}
def feasible(a,b,c,d):
    return any(edge(i,j)for i,j in product(pair(a,b),pair(c,d)))
def center(z,t):
    return any(edge(k,sat(t))and any(edge(i,x)for x in pair(*z[:2]))
               and any(edge(j,y)for y in pair(*z[2:]))for i,j,k in Q)
def test():
    assert len(S)==22 and len(W)==74
    for a,b in product(bits,repeat=2):
        assert any(edge(i,sat(a))and edge(j,sat(b))and S[k][2]==4 for i,j,k in Q)
    count=0
    for e,a,b,p in product(bits,bits,bits,marks):
        assert feasible(p,e,a,b)
        count+=1
    for e,f,p,q in product(bits,bits,marks,marks):
        assert feasible(p,e,f,q)==(e!=f or (p,q)!=('P','P'))
        count+=1
    print('Isolated exits and 32 two-vertex path tests passed.')
    assert count==32
    count=0
    for z in product(bits,repeat=4):
        if sum(z)==2:
            assert not any(center(z,t) for t in bits)
            continue
        maj=int(sum(z)>2)
        t=maj^(sum(z)%2)
        assert center(z,t) and not center(z,1-t)
        count+=1
        if sum(z)%2:
            for i,p in product(range(4),marks):
                assert center(z[:i]+(p,)+z[i+1:],t)
                count+=1
    assert count==74
    print('Three-vertex paths passed for all 16 binary lists and 64 marked instances.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    test()
