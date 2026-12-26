"""Check every binary input and pair choice for the local equations of cut.md."""
from itertools import product,combinations

def require(ok):
    if not ok:raise ValueError('failed')

def legal_pair(t,pair):
    i,j=pair
    return (t[i]!=t[j])==(i//2==j//2)

def solve(t):
    ends=[sum(t[i:i+2]) for i in range(0,8,2)]
    for bits in product((0,1),repeat=5):
        d=[v+b for v,b in zip(ends,bits)]
        if any(x not in (1,2) for x in d):continue
        z=[sum(bits[j:j+2])+bits[4] for j in (0,2)]
        if z[0]==z[1] or any(v==z[i//2] for i,v in enumerate(d)):continue
        if sum(x in (1,2) for x in z)!=1:continue
        return bits

def prescribed(t):
    f=[sum(t[i:i+2])for i in range(0,8,2)]
    k=sum(f[:2])%2
    odd=0 if k else 2
    even=2-odd
    c=next(x//2 for x in f[odd:odd+2] if x!=1)
    q=1-c
    mixed=even if f[even]==2*q else odd
    for bits in product((0,1),repeat=4):
        d=[v+b for v,b in zip(f,bits)]
        if any(x not in (1,2) for x in d):continue
        z=[sum(bits[j:j+2])+q for j in (0,2)]
        if z[mixed//2] not in (1,2) or z[1-mixed//2]!=3*q:continue
        if all(v!=z[i//2] for i,v in enumerate(d)):return bits+(q,)

if __name__=='__main__':
    pairs=list(combinations(range(4),2))
    count=passed=0
    union=set()
    for t in product((0,1),repeat=8):
        count+=bool(solve(t))
        if sum(t)%2==0:continue
        for p,r in product(pairs,repeat=2):
            if not legal_pair(t[:4],p) or not legal_pair(t[4:],r):continue
            require(prescribed(t))
            passed+=1
            union.add(t)
    require(passed==36*32)
    print('extendible input words',count,'of 256')
    print('verified equation witnesses',passed,'on',len(union),'distinct words')
