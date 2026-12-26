"""The even series, the two final obstructions and the endpoint cases."""
from check import *
U,Nmask,Y=(1<<22)-1,4122429,4126653
for k in (4,5):
    # Keep the 22 indices and omit the states with h=4 at bound four.
    A=tuple(sum(1<<j for j,(e,f,g)in enumerate(S)
                if b==e and d!=f and h<k and g<k and (not d*f%3 or h+g>=k))
            for b,d,h in S)
    if k==5:need(A==M)
    c=rel(assignments(C,2,k))
    step=mul(c,A)
    E1=mul(A,step)
    E2=mul(E1,step)
    E3=mul(E2,step)
    need(E1==E3 and E1!=E2)
    print("Path bound",k,"exterior sizes of the first three chains",
          *(sum(x.bit_count() for x in t)for t in (E1,E2,E3)))
    print("First and third relations agree.")
# The final contraction for X=P and even chain length.
a=parallel(exterior(star(P)),E2)
b=parallel(exterior(a),M)
f=frame(F,exterior(b))
g=parallel(exterior(f),exterior(rel(assignments(O,2))))
y=exterior(g)
print("Intermediate sizes",*(sum(x.bit_count()for x in t)for t in(a,b,f,g,y)))
need(not any(g[i]&M[0] for i in bits(M[0])))
need(not g[0]>>21&1 and not g[21]&1)
need(not y[0]&1 and not y[1]>>11&1 and not y[11]>>1&1)
need({(i,j)for i,j,k in W if k in (0,5)}=={(0,0),(1,11),(11,1)})
print("Final blockers (0,0), (1,11), (11,1) excluded.")
def source(x):
    r=sum(1<<i for i in N if M[i]&~x==0)
    need(image(M,r)==x)
    return r
for x,expected in ((P,Nmask),(Nmask,U)):
    r=source(x)
    ans=image(M,response(x))
    T=tuple(image(M,response(M[i]))for i in N)
    need(ans==image(T,r)==expected and project(T,r)==U)
    print("Input",x,"source",r,"forward",ans,"reverse",project(T,r))
for a,bx in [(0,0),(1,0),(0,1),(1,1)]:
    v=P if a else Nmask
    w=P if bx else Nmask
    h=0
    for i,j,k in W:
        if v>>i & w>>j & 1:h|=1<<k
    need(image(M,h)==U)
for a,bx,c in product((P,Nmask,2097150),repeat=3):
    need(any(a>>i & bx>>j & c>>k & 1 for i,j,k in W))
h=0
for i,j,k in W:
    if 2097150>>i & 2097150>>j & 1:h|=1<<k
need(image(M,h)==Y and not M[3]&~(P&Nmask))
for x,trials in ((P,(0,3,7)),(Nmask,(0,2,8))):
    for i in bits(x):
        need(any(not M[t]&~M[i]for j in trials for t in (j,S.index((1-S[j][0],3-S[j][1],S[j][2])))))
print("Two masks, isolated vertices and singleton joins checked.")
# Recheck every pair of internal states independently against explicit words.
need(E2[0]==E2[21]==2097150)
free=exterior(frame(F,[U]*22))
need(not free[0]>>21&1 and not free[21]&1)
print("Even with the other two ports free, F excludes opposite saturated partners.")
E=graph60()
adj=adjacency(E,60)
def complement(x):
    b,d,h=S[x]
    return S.index((1-b,3-d,h))
D=[0]*22
rows=Path(__file__).with_name("pairs.txt").read_text("ascii").splitlines()
need(len(rows)==166)
for row in rows:
    i,j,*labels=map(int,row.split())
    need(0<=i<11 and j in N and len(labels)==60 and all(0<=x<len(W)for x in labels))
    words=[W[x]for x in labels]
    need(words[0][2]==i and words[59][2]==j)
    for u,v in E:
        p=words[u][sorted(adj[u]).index(v)]
        q=words[v][sorted(adj[v]).index(u)]
        need(M[p]>>q&1)
    D[i]|=1<<j
    D[complement(i)]|=1<<complement(j)
for i in N:
    v=0 if i in (5,10,15,20)else 3145695 if i in (1,2,16,17)else 1048542
    need(D[i]==v==response(1<<i))
need(sum(y.bit_count()for y in D)==332)
enablers=[i for i in N if D[i]&M[7]]
need(enablers==[1,2,16,17])
print("All 332 internal pairs checked against explicit word assignments.")
print("Exactly these internal input states allow exterior 7:",enablers)

