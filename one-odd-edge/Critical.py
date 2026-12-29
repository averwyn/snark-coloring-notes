"""Check the local completions at the cyclic threshold six and the 6+4 split."""
from OneEdge import path, BITS
from itertools import product,combinations
from math import prod

def local():
    # b,z,u,v in Cyclic.md. Center contacts e,a.
    choices={(0,0,0,1):(0,1),(0,0,1,0):(0,1),(0,1,0,0):(1,0),(0,1,1,1):(0,1)}
    for four in product(BITS,repeat=4):
        if sum(four)%2==0:continue
        i,a,c,d=four
        h,e=[z^i for z in choices[tuple(x^i for x in four)]]
        assert path(((i,h),(e,),(a,),(c,d)),(None,)*4)
    for i,j,k,v,m,n in product(BITS,repeat=6):
        if (i+j+k+v+m+n)%2==0:continue
        T=1^v^m^n
        h=int(i+j+k>=2)
        assert path(((T,v),(m,n)),(None,None))
        assert path(((i,h),(T,),(j,k)),(None,None,None))
    for i,j,k,h,m,n in product(BITS,repeat=6):
        if (i+j+k+h)%2==0:continue
        T=int(i+j+k+h<2)
        v=1^T^m^n
        assert path(((T,v),(m,n)),(None,None))
        for tag in (None,'P','N'):
            assert path(((i,h),(T,),(j,k)),(tag,None,None))
            assert path(((i,h),(T,),(j,k)),(None,None,tag))
    print("8 four-vertex table entries, 32 fallback tuples, 32 first-choice tuples passed.")

def split():
    # Each product set lies in {0,1}^2 encoded as parities.
    # Assign Y freely and adversarially to each C choice (up to symmetry).
    pairs=list(product(BITS,repeat=2))
    supports=list(combinations(pairs,3))+[tuple(pairs)]
    tested=0
    for C,D in product(supports,repeat=2):
        for rows in product(list(product(BITS,repeat=2)),repeat=len(C)):
            good=False
            for (w,f),(y,z) in zip(C,rows):
                for (t,g),phase in product(D,BITS):
                    if g==f:continue
                    for bit in BITS:
                        if y==z==bit:continue
                        left=(0,w)
                        right=(phase,t^phase)
                        if path((left,(bit,),right),(None,)*3):
                            good=True
                            break
                    if good:break
                if good:break
            assert good
            tested+=1
    print(tested,"adversarial boundary choices for the 2+2+2 split passed.")

def rank():
    votes=[]
    for w,f,y in product(range(5),range(5),range(3)):
        if w+f+y==6 and (w|f|y)%2==0:votes.append((w,f,y))
    assert set(votes)=={(4,2,0),(2,4,0),(2,2,2),(4,0,2),(0,4,2)}
    allowed=set()
    for z in product(BITS,repeat=3):
        w,f,y=z
        for count in range(1,11):
            if count*w>4 or count*f>4 or count*y>2:continue
            if w*f and count>1:continue
            if count*sum(z)>=4:allowed.add(tuple(count*u for u in z))
    assert allowed=={(4,0,0),(0,4,0),(2,0,2),(0,2,2)}
    print("All five six-position patterns and four rank-two outside patterns checked.")

if __name__=='__main__':
    local()
    rank()
    split()
