"""The two simultaneous boundary tests and their transfer through a chain."""
from pathlib import Path
from base import S,M,W,T,Q,U,P,N,Y,bits,flip,dual,img,val,chain
from itertools import product
from functools import lru_cache
initial=(T,2046)
common=[(0,3991041),(0,2047),(Q,57)]
white=common+[(N,0),(2130945,Q),(Q,2156033)]
black=common+[(U,0),(Q,3728897)]
adj=[(2130945,2156542),(Y,2095104)]
one=(Q,3720961)
@lru_cache(None)
def pre(s):
    a=val(i for i in range(22)if not M[i]&~s)
    assert img(a)==s
    return a
def dominates(s,t):
    return all(not y&~x for x,y in zip(s,t))
def check(marked,dist,act):
    def rule(p,w):
        r=tuple(map(act,p))
        assert any(dominates(r,t)for t in w),(marked,dist,p,r)
    rule(initial,white if not marked else black+([one] if not dist else adj if dist==1 else []))
    for p in white:rule(p,black if marked else white)
    for p in black+adj:rule(p,black)
    rule(one,black if dist else black+adj)
def main():
    assert T==2097153 and Q==2097150 and U==4194303 and N==4122429 and Y==4126653
    assert all(a&2 or b&1 for a,b in black)
    # Direct closing tests, for all 22^2 raw terminal pairs with both orientations of bits.
    for i,j in product(range(22),repeat=2):
        R=[0]*22
        R[i]|=M[j];R[flip(i)]|=M[flip(j)]
        a,b=(img(k,R)for k in initial)
        assert bool(a&2)==(i in (0,21)and j in (0,21))
        assert bool(b&1)==(0<i<21 and 0<j<21 and S[i][0]==S[j][0])
    print("Closing equivalence for 484 pairs passed.")
    half={img(a)for a in range(2048)}
    assert len(half)==28
    for s in half:pre(s)
    print("Possible profiles bounded by",len(half)**3)
    for X in (P,N):
        L=chain([X])
        check(True,0,lambda s:img(pre(s),L))
    print("The two singleton rules passed, including two consecutive singletons.")
    cnt={}
    for line in Path('corridor/basis.txt').read_text().splitlines():
        k,n,*L=map(int,line.split())
        assert n==sum(t.bit_count()for t in L)and len(L)==22
        if k in (13,31,32,33):
            check(k!=13,k%10-1,lambda s:img(pre(s),L))
            cnt[k]=cnt.get(k,0)+1
    assert cnt=={13:91,31:2,32:18,33:122}
    print('Sufficient exterior relations by tag',cnt)
    # A size-independent direct certificate without a table.
    for pair in [(0,5),(0,10)]:
        L=[0]*22
        for i,j in [(0,0),pair]:
            for a in ([5,20]if i in (5,20)else [i]):
                for b in ([5,20]if j in (5,20)else [j]):
                    L[a]|=M[b];L[flip(a)]|=M[flip(b)]
        for marked in [False,True]:check(marked,2,lambda s:img(s,L))
    print('Both elementary two-witness certificates passed.')
    # Once a length-six relation is full, another marked vertex preserves it.
    from base import out
    for x in (P,N):assert img(out(U,x))==U
    for k in (5,6):
        for w in product((P,N),repeat=k):assert all(z==U for z in chain(w))
    print('Long-path stabilization passed.')
if __name__=='__main__':main()
