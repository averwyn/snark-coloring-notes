"""Exact bit and Tait checks for the explicit 13-vertex bank. No dependencies."""
from itertools import product

def need(x):
    if not x:raise ValueError("verification failed")

def graph(s):
    n=ord(s[0])-63
    need(n==13 and len(s)==14)
    E=[]
    for j in range(1,n):
        for i in range(j):
            q=j*(j-1)//2+i
            if ((ord(s[1+q//6])-63)>>(5-q%6))&1:E.append((i,j))
    return sorted(E)

def validate(E):
    A=[set()for x in range(13)]
    for x,y in E:
        need(x<y and y not in A[x] and not A[x]&A[y])
        A[x].add(y)
        A[y].add(x)
    need([len(a)for a in A]==[2]*3+[3]*10)
    for x,y in E:
        seen={0}
        queue=[0]
        for v in queue:
            for u in A[v]-seen:
                if {u,v}=={x,y}:continue
                seen.add(u)
                queue.append(u)
        need(len(seen)==13)
    return A

def tait(E):
    used=[0]*13
    def rec(i):
        if i==len(E):return True
        a,b=E[i]
        for c in (1,2,4):
            if (used[a]|used[b])&c:continue
            used[a]|=c
            used[b]|=c
            if rec(i+1):return True
            used[a]^=c
            used[b]^=c
        return False
    return rec(0)

def bound(A,d):
    mixed={i for i in range(13)if d[i]%3}
    seen=set()
    limit=0
    for v in mixed:
        if v in seen:continue
        queue=[v]
        seen.add(v)
        edges=0
        for u in queue:
            nbr=A[u]&mixed
            if len(nbr)>2:return 99
            edges+=len(nbr)
            for w in nbr-seen:
                seen.add(w)
                queue.append(w)
        if edges!=2*(len(queue)-1):return 99
        limit=max(limit,len(queue))
    return limit

def enumerate_bits(A,E):
    order=[]
    while len(order)<13:
        order.append(max((i for i in range(13)if i not in order),
                         key=lambda i:(len(A[i]&set(order)),-i)))
    d={}
    vals={}
    witness={}
    def rec(k):
        if k<13:
            x=order[k]
            for w in product((0,1),repeat=3):
                z=sum(w)
                h=dict(zip(sorted(A[x]|({-1}if x<3 else set())),w))
                if any(d[y]==z or vals[y][x]!=h[y]for y in A[x]if y in d):continue
                d[x]=z
                vals[x]=h
                rec(k+1)
                del vals[x],d[x]
            return
        b=bound(A,d)
        if b>5:return
        t=sum(1<<i for i in range(3)if d[i]%3)
        a=sum(vals[i][-1]<<i for i in range(3))
        word=''.join(str(vals[u][v])for u,v in E)
        witness[t,a]=min(witness.get((t,a),(99,'')),(b,word))
    rec(0)
    return witness

def main():
    s='LC`QPW_C?C?F?M'
    E=graph(s)
    A=validate(E)
    need(not tait(E))
    print('Connected, bridgeless, triangle-free and non-Tait:',s)
    print('Internal edges',E)
    W=enumerate_bits(A,E)
    need(set(W)==set(product(range(1,8),range(8))))
    print('Exactly 56 of 64 type and bit combinations pass.')
    print('All port bits zero. Port types 0,1,2 followed by bound and internal bits.')
    for t in range(1,8):
        print(''.join('M'if t>>i&1 else'S'for i in range(3)),*W[t,0])
    print('Largest bound over the six nonconstant type words',max(W[t,0][0]for t in range(1,7)))
if __name__=='__main__':main()
