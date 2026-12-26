"""Proof of the path and endpoint tests for an edge cover. Python 3.10+."""
from check import M, N, O, pairs, product, read, here, bits, image, sub, has, need
L=(2099005,2099129,4065278,4124673)
P,_=read(here/'profiles.txt',131)
Q,_=read(here/'seed/seed218.txt',218)
R=[M,*P.values(),*Q.values()]

def mini(X):
    r=[]
    for x in sorted(set(X),key=lambda z:(z.bit_count(),z)):
        if not has(x,r):r.append(x)
    return tuple(r)

def center(m):
    # Use a specified mask at the leaf. At the center take all states
    # compatible with every state in that mask, retaining a full L mask.
    X={sum(1<<i for i in N if sub(b,m[i]))for b in L}
    return tuple(sorted(a for a in X if has(a,L) and not any(a!=b and sub(a,b)for b in X)))

need(all(O(a,b)&c for a,b,c in pairs(L,3)))
need(all(sub(L[1],Q[15][i])for i in bits(L[0])))
starts=mini(O(a,b)for a,b in pairs(L,2))
Y=starts
for j in range(100):
    U=mini(image(y,m)for y,m in product(Y,R))
    T=mini([*Y,*(O(u,x)for u,x in product(U,L))])
    if T==Y:break
    Y=T
else:raise ValueError('no closure')
# Every possible path starting at any two L masks and using one or
# more edges admits a superset of some mask in U at the far end.
def safe(a,b):return all(O(a,b)&u for u in U)
print('Path closure. Starts, outgoing, incoming:',len(starts),len(Y),len(U))
print('Minimal arriving masks:',U)
bad=[(i,j)for i,j in pairs(range(4),2)if not safe(L[i],L[j])]
need(bad==[(0,2),(1,2)],bad)
groups={}
for name,table,expect in [('P',P,42),('Q',Q,164)]:
    count=0
    for i,m in table.items():
        c=center(m)
        if c:
            groups.setdefault(c,[]).append((name,i))
            count+=1
    need(count==expect)
    print(name,'cover records',count)
failures=[(a,b)for a,b in pairs(groups,2)if not any(safe(x,y)for x,y in product(a,b))]
need(len(failures)==1)
a,b=failures[0]
if len(groups[a])>len(groups[b]):a,b=b,a
need(groups[a]==[('P',25),('Q',15),('Q',16)])
need(groups[b]==[('P',89),('P',91),('P',129),('Q',37),('Q',60)])
print('Exceptional pair of classes toward leaves:',groups[a],groups[b])
print('Distinct center options:',len(groups),'unordered pairs checked:',len(groups)*(len(groups)+1)//2)
print('Edge cover endpoint tests passed.')
