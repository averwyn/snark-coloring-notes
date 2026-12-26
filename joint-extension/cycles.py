"""Complementary checks for ordinary vertices and mixed pairs on branch cycles."""
from check import M, N, O, S, W, bits, image, need, product
P, Q, U = 3995577, 2097150, 4194303
sat = (0, 21)
mixed = tuple(bits(Q))
T = {1: M}
for j in range(2, 8):
    T[j] = tuple(image(O(row, P), M) for row in T[j-1])
need(T[6] == T[7] == (U,)*22)
def ok(j, i, k):
    return bool((T[j][i] >> k) & 1)
def mask(indices):
    return sum(1 << i for i in set(indices))
def opposite(a, b):
    return S[a][0] != S[b][0]
term = {image(O(a, b), M) for a, b in product((P,Q), repeat=2)}
need(term == {3729201,4126653,U})
for a in sat:
    for b in sat:
        for j in range(2, 7):
            need(ok(j,a,b) == (j != 3 or a != b))
for m in term:
    need(all((m>>i)&1 for i in sat))
    need(image(O(m,P),M) == U)
# With two saturated neighbours of given bits the remaining possible states
# are exactly E[x,y]. A single only has one exterior contact.
E = {(x,y): O(M[sat[x]],M[sat[y]]) for x,y in product(range(2),repeat=2)}
for (x,y), m in E.items():
    need(m & Q == m)
    need(all(m & z for z in term))
    for j in range(2,7):
        w = image(m,T[j])
        need(all(w>>s & 1 for s in sat))
        if j >= 3:
            need(w == U)
        for (a,b), n in E.items():
            need(bool(w & n) == (j != 2 or x != y or a != b or x == a))
print("Single-vertex endpoint tests passed for all five link types and three terminal masks.")
for i,k in product(mixed, repeat=2):
    need(ok(2,i,k) == (not opposite(i,k)))
    need(ok(4,i,k))
    if S[i][2] >= 3:
        need(ok(5,i,k))
        if opposite(i,k): need(ok(3,i,k))
for s,i in product(sat,mixed):
    if S[i][2] >= 3:
        if opposite(i,s): need(ok(2,i,s))
        need(ok(4,i,s))
    if opposite(i,s): need(ok(4,i,s))
    for j in (3,5,6): need(ok(j,i,s))
for i in mixed:
    need(all(m >> i & 1 for m in term) or S[i][2] < 3)

# The two given saturated bits come from the cycle. Choose the outer bits
# x, y and a position (-1 for neither) to which three units can be assigned.
n = 0
for a,b,x,y in product(range(2),repeat=4):
    if a^b^x^y != 1: continue
    for mark in (-1,0,1):
        h,g = 3*(mark==0), 3*(mark==1)
        t = 1-(a if a==x else b)
        d,e = a+x+t,b+y+t
        def idx(*s):return S.index(s)
        l,r = idx(t,d,4-h),idx(t,e,4-g)
        i,k = idx(x,d,h),idx(y,e,g)
        need((idx(a,d,0),i,l) in W and (idx(b,e,0),k,r) in W)
        need(ok(1,l,r))
        if a!=b and mark==0 and x==y==b:
            need(all(ok(3,i,p) for p in mixed))
        n += 1
print("Verified",n,"pair templates including the exceptional equality on a three-edge link.")
# An alternative construction on cycles with paired positions.
normal = (0,15,19)
need(all(ok(2,i,k) for i,k in product(normal,repeat=2)))
need(ok(2,1,1))
# Word order (incoming edge, outgoing edge, outside slot).
zero = (0,0,0)
one = (1,1,15)
first = (1,15,1)
second = (17,6,19)
for w in (zero,one,first,second):need(w in W)
for u,v in ((zero,one),(one,zero),(zero,first),(first,second),(second,zero)):
    need(ok(1,u[1],v[0]))
print("Alternating runs and oriented defect pairs verified.")
