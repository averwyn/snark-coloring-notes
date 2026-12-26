"""Check the 106-vertex bridge example, using no external tables."""
from itertools import product
from functools import lru_cache
def need(x):
 if not x:raise ValueError("test failed")
H=[(0,1),(0,2),(1,3),(1,4),(2,5),(2,6),(3,5),(3,6),(4,5),(4,6)]
def edges(s):
 n=ord(s[0])-63
 return [(i,j)for j in range(1,n) for i in range(j)
         if ((ord(s[1+(j*(j-1)//2+i)//6])-63) >> (5-(j*(j-1)//2+i)%6))&1]
R=edges("MSP@PGOC?Q?o?M?L?")
class Model:
 def __init__(self,k):
  self.k=k
  self.S=[(b,d,h)for b in range(2)for d in range(b,b+3)
                     for h in range(k if k and d%3 else 1)]
  self.N=range(len(self.S))
  self.C=tuple(sum(1<<i for i,(c,e,j)in enumerate(self.S)
       if b==c and d!=e and (not (d*e%3) or h+j>=k))for b,d,h in self.S)
  self.words=[(i,j,l)for i,j,l in product(self.N,repeat=3)
    for (a,d,h),(b,e,s),(c,f,t) in [(self.S[i],self.S[j],self.S[l])]
    if d==e==f==a+b+c and (not k or not d%3 or (h+s+t==k-1 and min(h,s,t)==0))]
 @lru_cache(None)
 def O(self,a,b):
  return sum(1<<k for k in {k for i,j,k in self.words if a>>i&b>>j&1})
 def image(self,x):
  r=0
  for i in self.N:
   if x>>i&1:r|=self.C[i]
  return r
 def cycle_inner(self,other):
  M=self.C
  for a in other:M=tuple(self.image(self.O(row,a))for row in M)
  return sum(1<<c for c in {c for a,b,c in self.words if M[a]>>b&1})
 def fragment(self,edges,p):
  n=max(max(e) for e in edges)+1
  adj=[set()for i in range(n)]
  for a,b in edges:adj[a].add(b);adj[b].add(a)
  need(all(len(z)==3-(x<p) for x,z in enumerate(adj)))
  order=[]
  while len(order)<n:
   order.append(max((i for i in range(n)if i not in order),key=lambda x:(len(adj[x]&set(order)),-x)))
  d={};vals={};res=[0]*len(self.S)
  def dfs(l):
   if l<n:
    x=order[l]
    for a in product(range(2),repeat=3):
     z=sum(a)
     port=dict(zip(sorted(adj[x]|({-1}if x<p else set())),a))
     if any(z==d[y]or vals[y][x]!=port[y] for y in adj[x]if y in d):continue
     d[x]=z;vals[x]=port
     dfs(l+1)
     del d[x],vals[x]
    return
   cap=[0]*p;component=[-1]*p
   if self.k:
    mixed={x for x in d if d[x]%3}
    done=set()
    for x in mixed:
     if x in done:continue
     L=[x];done.add(x);m=0
     for u in L:
      Z=adj[u]&mixed
      if len(Z)>2:return
      m+=len(Z)
      for v in Z-done:done.add(v);L.append(v)
     if len(L)>self.k or m!=2*(len(L)-1):return
     for u in L:
      if u<p and len(adj[u]&mixed)<=1:
       cap[u]=self.k-len(L);component[u]=x
   def offer(i,h):return self.C[self.S.index((vals[i][-1],d[i],h))]
   if p==1:res[0]|=1<<self.S.index((vals[0][-1],d[0],cap[0]));return
   options=[(cap[0],cap[1])]
   if component[0]>=0 and component[0]==component[1]:
    options=[(t,cap[0]-t)for t in range(cap[0]+1)]
   for a,b in options:
    m=offer(0,a)
    for s in self.N:
     if m>>s&1:res[s]|=offer(1,b)
  dfs(0)
  return res[0] if p==1 else tuple(res)

def validate(E,target):
 n=len(target)
 adj=[set()for _ in range(n)]
 for a,b in E:
  need(a!=b and b not in adj[a] and not adj[a]&adj[b])
  adj[a].add(b)
  adj[b].add(a)
 need([len(S)for S in adj]==target)
 def connected(ex):
  L=[0]
  seen={0}
  for u in L:
   for v in adj[u]-seen:
    if {u,v}!=ex:seen.add(v);L.append(v)
  return len(seen)==n
 need(connected(set()))
 return [{a,b}for a,b in E if not connected({a,b})]

def edge_colorable(E):
 used=[0]*14
 def rec(i):
  if i==len(E):return True
  a,b=E[i]
  for c in (1,2,4):
   if (used[a]|used[b])&c:continue
   used[a]|=c;used[b]|=c
   if rec(i+1):return True
   used[a]^=c;used[b]^=c
  return False
 return rec(0)

def shift(E,h):
 return [(a+h,b+h)for a,b in E]

def pentagon(pieces):
 E=[(i,(i+1)%5)for i in range(5)]
 offset=5
 for i,Z in enumerate(pieces,1):
  E+=shift(Z,offset)+[(i,offset)]
  offset+=max(max(e)for e in Z)+1
 return E

def main():
 need(validate(R,[2,2]+[3]*12)==[])
 need(not edge_colorable(R))
 need(validate(H,[2]+[3]*6)==[])
 V=pentagon([H]*4)
 A=pentagon([V,H,H,V])
 validate(V,[2]+[3]*32)
 validate(A,[2]+[3]*84)
 core=A+shift(H,85)+[(0,85)]
 graph=A+shift(H,85)+shift(R,92)+[(0,92),(85,93)]
 need({0,85} in validate(core,[3]*92))
 need({0,92} in validate(graph,[3]*106))
 print('Checked both cubic graphs, bridge edges, and the non-Tait piece.')
 for k in [5,6]:
  f=Model(k)
  h=f.fragment(H,1)
  u=f.image(h)
  v=f.image(f.cycle_inner([u]*4))
  a=f.cycle_inner([v,u,u,v])
  m=f.fragment(R,2)
  print('k',k,'H offer',u,'V offer',v,'A inner',a,'piece pairs',sum(x.bit_count()for x in m))
  direct=bool(a&u)
  joined=any(m[i]&h for i in f.N if a>>i&1)
  need(direct==joined==(k==6))
  if k==5:
   need((u,v,a)==(3991353,3179553,0))
   P=3995577
   need(all(m[i]&P==P for i in f.N if P>>i&1))
 print('Both graphs satisfy P6 and fail P5. The piece contains P x P.')

if __name__=='__main__':main()
