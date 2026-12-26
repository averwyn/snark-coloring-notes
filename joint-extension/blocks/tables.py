"""Projection at a P terminal and the four-leaf test on three supplied tables."""
from bridge import Model,need
from pathlib import Path
from itertools import product
P,Q=3995577,2097150
F=Model(5)
O,M,I,N=F.O,F.C,F.image,F.N
def states(x):
 return [i for i in N if x>>i&1]
def sub(x,y):
 return x&~y==0
def rows(file,n):
 T=[]
 for line in (Path(__file__).parent/file).read_text("ascii").splitlines():
  flag,name,size,*data=line.split()
  r=tuple(map(int,data))
  need(len(r)==22 and all(0<=x<2**22 for x in r))
  need(sum(x.bit_count()for x in r)==int(size))
  T.append(r)
 need(len(T)==n)
 return T
def im(m,s):
 x=0
 for i in states(s):x|=m[i]
 return x
def leaf(x,y):
 return I(O(x,y))
def opposite(s):
 return Q if s==P else P
def main():
 g=sum(1<<i for i in N if sub(M[i],P))
 need(g==2063358 and I(g)==P)
 H=4126653
 need(sub(P,H))
 t=leaf(P,Q)
 need(t==3729201 and O(t,t)==2097153 and I(O(t,t))&O(t,t)==0)
 def closes(x,y,same):
  if same:return bool(I(O(x,y))&O(t,t))
  return bool(I(O(x,t))&O(y,t))
 for x in [P,Q]:
  for i in N:
   if not x>>i&1:
    need(closes(leaf(x|1<<i,opposite(x)),t,True))
 for file,n in [('profiles.txt',131),('seed218.txt',218),('a14.txt',134)]:
  T=rows(file,n)
  for r in T:
   need(tuple(sum(1<<j for j in N if r[j]>>i&1)for i in N)in T)
  need(all(im(r,4194303)==4194303 and all(r) for r in T))
  offers={im(r,g)for r in T}
  need(all(sub(H,x)for x in offers))
  if file!='profiles.txt':need(offers=={4194303})
  print(file,'P propagation',sorted(offers))
  for a,b in product([P,Q],repeat=2):
   rows_ab=[r for r in T if all(sub(b,r[i])for i in states(a))]
   for r in rows_ab:
    for same in [True,False]:
     need(any(closes(leaf(1<<i,opposite(a)),leaf(1<<j,opposite(b)),same)
              for i in N for j in states(r[i])))
   print('   ',a,b,'rows',len(rows_ab),'both positions passed.')
 print('All table checks passed.')
if __name__=='__main__':main()
