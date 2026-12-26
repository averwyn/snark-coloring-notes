"""Exact finite checks for the N split. Python 3.10+, standard library only."""
from functools import lru_cache
from itertools import combinations_with_replacement, product

def need(ok, message="invalid N-split calculation"):
    if not ok:
        raise ValueError(message)

def bits(v):
    while v:
        lb = v & -v
        yield lb.bit_length() - 1
        v -= lb

S = [(c, d, h) for c in (0, 1) for d in range(c, c + 3)
     for h in range(5 if d % 3 else 1)]
idx = range(len(S))
N, U, Q = 4122429, (1 << 22) - 1, 2097150
def edge(i, j):
    b, d, h = S[i]
    c, e, k = S[j]
    return b == c and d != e and (d * e % 3 == 0 or h + k >= 5)

def word(w):
    b, d, h = zip(*(S[i] for i in w))
    return all(x == sum(b) for x in d) and (d[0]%3 == 0 or (sum(h)==4 and min(h)==0))

W = [w for w in product(idx, repeat=3) if word(w)]
M = tuple(sum(1 << j for j in idx if edge(i,j)) for i in idx)
need(len(S)==22 and len(W)==74)
@lru_cache(None)
def offer(x,y):
    a = 0
    for i,j,k in W:
        if x >> i & y >> j & 1:
            a |= 1 << k
    return a

def image(x, r):
    y = 0
    for i in bits(x):
        y |= r[i]
    return y

def compose(a, b):
    return tuple(image(x, b) for x in a)

def step(x):
    return image(offer(x,N),M)

T={1:M}
for j in range(2,6):
    T[j] = tuple(step(x)for x in T[j-1])
need(T[4]==T[5]==(U,)*22)
need(offer(N,N)&N)
need(image(offer(N,N),M)==U and step(U)==U)
need(all(T[j][i]>>k&1 for i,k,j in product((0,21),(0,21),(2,3,4))))
need(all(bool(T[2][i]>>j&1)==(S[i][0]==S[j][0]) for i in bits(Q) for j in bits(Q)))

C=[M[0], M[21]]
need(all(C[x] == sum(1<<i for i,(b,d,h) in enumerate(S) if b==x and d%3)
         for x in (0,1)))
B = [offer(C[x],C[y]) for x,y in combinations_with_replacement((0,1),2)]
L = [tuple(offer(1<<i, c)for i in idx) for c in C]
end = [1,1<<21] + B + [image(U,m) for m in L]
need(all(end))
need(all(offer(C[x],C[y]) & C[z] for x,y,z in product((0,1), repeat=3) if x+y+z in (1,2)))
need(all(not offer(c,c) & c for c in C))
need(all(image(a,T[2]) & (1<<s) for a in B for s in (0,21)))

def verify_routes():
    print("Link sizes", [sum(x.bit_count() for x in T[j]) for j in range(1,6)])
    print("Endpoint masks",end)
    # A full route ends with a link. A prefix consists of (link, B1 bit) pairs.
    # 'one' records the bit in a one-pair prefix of link length 2.
    # 'alt' records the starting and next bits of an alternating string.
    first = (tuple(end),True,None,((0,1),(1,0)))
    seen = {first}
    queue = [first]
    for vec,empty,one,alt in queue:
        for j in (2,3,4):
            a = tuple(image(r,T[j])for r in vec)
            bad = {(i,k)for i,x in enumerate(a)for k,y in enumerate(end)if not x&y}
            model = set()
            if j==2:
                model.update((2+2*x,2+2*y)for x,y in alt)
                if one is not None:
                    model.add((1-one,1-one))
            need(bad==model)
            for bit,m in enumerate(L):
                state = (tuple(image(r,m)for r in a),False,
                         bit if empty and j==2 else None,
                         tuple((x,1-y)for x,y in alt if j==2 and bit==y))
                if state not in seen:
                    seen.add(state)
                    queue.append(state)
    print("Closed prefix states",len(queue),"endpoint tests",len(queue)*3*len(end)**2)
    steps = {compose(a,T[j])for a in L for j in (2,3,4)}
    products = set(steps)
    while True:
        need(all(any(r>>i&1 for i,r in enumerate(p))for p in products))
        new = products | {compose(x,y)for x in products for y in steps}
        if products==new:
            break
        products = new
    print("Circuit steps",len(steps),"closed products",len(products))

def verify_repairs():
    # At an isolated vertex of H give two parallel links opposite bits.
    for x in (0,1):
        need(offer(C[0],C[1]) & C[x])
    # A switched leaf a at a B3 neighbor has two outside bits p,q.
    # If the two links end at the same B1 with direct bit b, (b,p,q)
    # has to be nonconstant. The stronger common-end check suffices.
    for y,z,b in product((0,1),repeat=3):
        def works(p,q,x):
            s=x+y+z
            return (s in (1,2) and p+q+x==3-s and b+p+q in (1,2)
                    and word((S.index((p,3-s,0)),S.index((q,3-s,0)),S.index((x,3-s,4))))
                    and word((S.index((y,s,0)),S.index((z,s,0)),S.index((x,s,4))))
                    and edge(S.index((x,s,4)),S.index((x,3-s,4))))
        need(any(works(p,q,x)for p,q,x in product((0,1),repeat=3)))
    # With distinct B1 neighbors the other saturated end of a link
    # of length two accepts the state provided by either pair of bits.
    need(all(image(offer(C[x],C[p]),T[2])>>(21*a)&1
             for x,p,a in product((0,1),repeat=3)))
    print("All local changes verified.")

if __name__=="__main__":
    verify_routes()
    verify_repairs()
