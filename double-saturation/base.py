from itertools import product, combinations
from functools import lru_cache
S=[(b,d,h) for b in range(2) for d in range(b,b+3) for h in range(5 if d%3 else 1)]
P,N,U,T=3995577,4122429,4194303,2097153
Y=P|N;Q=U^T
I=range(22)
def bits(x):
 while x:
    yield (x&-x).bit_length()-1
    x&=x-1
def val(s):return sum(1<<i for i in set(s))
def flip(i):
 b,d,h=S[i];return S.index((1-b,3-d,h))
def sym(i):return val([i,flip(i)])
def dual(x):return val(flip(i) for i in bits(x))
M=tuple(val(j for j,(c,e,k) in enumerate(S) if b==c and d!=e and (d*e%3==0 or h+k>=5)) for b,d,h in S)
W=[(i,j,k) for i,(a,d,h) in enumerate(S)for j,(b,e,l)in enumerate(S) for k,(c,f,m)in enumerate(S)if d==e==f==a+b+c and (d%3==0 or (min(h,l,m)==0 and h+l+m==4))]
@lru_cache(None)
def out(x,y):
 return val(k for i,j,k in W if (x>>i)&(y>>j)&1)
def img(s,R=M):
 x=0
 for i in bits(s):x|=R[i]
 return x
def atom(i):return img(sym(i))
def prod(x,y):return tuple(y if x>>i&1 else 0 for i in I)
def star(X):return tuple(val(j for i,j,k in W if i==a and X>>k&1)for a in I)
def comp(X,Y):return tuple(img(x,Y)for x in X)
def tp(A):return tuple(val(i for i,x in enumerate(A) if x>>j&1) for j in I)
@lru_cache(None)
def ext(X):return comp(M,comp(star(X),M))
def chain(seq):
 r=M
 for x in seq:r=comp(r,comp(star(x),M))
 return r
def ssm(A,B):return all((a&~b)==0 for a,b in zip(A,B))
def trim(z):
 z=sorted(z,key=lambda a:sum(x.bit_count() for x in a));t=[]
 for i in z:
    if not any(ssm(j,i) for j in t):t.append(i)
 return t
def starsets(start):
 seen={start:()}
 for a in list_iter(seen):
    for t in (P,N):
        x=img(out(a,t))
        if x not in seen:seen[x]=seen[a]+(t,)
 return seen
def list_iter(D):
 q=list(D)
 for i in q:
    yield i
    if len(q)<len(D):q.extend(list(D)[len(q):])
targets=[sym(0),sym(5)|sym(10),sym(4)|sym(5),sym(9)|sym(10)]
events=[targets[0]|x for x in targets[1:]]
trials=[atom(0),atom(3),atom(8),atom(2)|atom(7)]
assert len(W)==74
