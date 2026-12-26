"""Check three-terminal offers using the ordered bank enumeration in Mixed.zip."""
from collections import Counter
from functools import lru_cache
from itertools import product,combinations_with_replacement as pairs
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import os,subprocess

here=Path(__file__).resolve().parent
companion=next(d for d in [here.parent,here.parent.parent/'joint'/'release'] if (d/'Mixed.zip').is_file())

def need(x):
    if not x:raise ValueError("verification failed")

# State convention used for the local offer tests.
states=[(b,d,h)for b in range(2)for d in range(b,b+3)for h in range(5 if d%3 else 1)]
N=range(22)
M=tuple(sum(1<<j for j,(c,e,k)in enumerate(states)
       if b==c and d!=e and (not d*e%3 or h+k>=5))for b,d,h in states)
P,Q=3995577,2097150
A,B,U,J=3729201,3733425,3991353,4097085
F=[A,B,U,J]
T=4126653
full=4194303

def bits(q):
    while q:
        z=q&-q
        yield z.bit_length()-1
        q-=z

def image(x,m=M):
    r=0
    for i in bits(x):r|=m[i]
    return r

def sub(a,b):
    return a&~b==0

def force(x):
    s=sum(1<<i for i in N if sub(M[i],x))
    need(image(s)==x)
    return s

# three.cpp uses length 5-h for mixed states, with saturated indices 0 and 11.
def index(i):
    b,t=divmod(i,11)
    if not t:return 21*b
    d,u=divmod(t-1,5)
    return 10*b+1+5*d+4-u

@lru_cache(None)
def from_length(x):
    return sum(1<<index(i)for i in bits(x))

def triples(data):
    need([states[index(i)]for i in N]==[(i//11,(1+(i%11-1)//5 if i%11 else 3*(i//11)),
          (4-(i%11-1)%5 if i%11 else 0))for i in N])
    for line in data.splitlines():
        flag,name,size,*z=line.split()
        z=list(map(int,z))
        need(len(z)==484 and all(0<=x<=full for x in z))
        yield [(index(i),index(j),from_length(z[i*22+j]))for i,j in product(N,repeat=2)if z[i*22+j]]

def offer(D,x,y):
    r=0
    for i,j,z in D:
        if x>>i & y>>j & 1:r|=z
    return image(r)

def verify(data):
    need(sub(A,U)and sub(U,P)and sub(P,T))
    for x in F+[Q,P]:
        need(force(x)&T)
    need(force(U)&U and force(P)&P)
    for name,n in [('profiles.txt',131),('seed218.txt',218),('a14.txt',134)]:
        rows=[tuple(map(int,line.split()[3:]))for line in (companion/'blocks'/name).read_text('ascii').splitlines()]
        need(len(rows)==n)
        for r in rows:
            need(len(r)==22 and sub(T,image(force(U),r)))
            need(tuple(sum(1<<i for i in N if r[i]>>j&1)for j in N)in rows)
        print(name,len(rows),'rows send U to a superset of T')
    one=[(i,j,1<<k)for i,j,k in product(N,repeat=3)
        for (a,d,h),(b,e,m),(c,f,l)in [(states[i],states[j],states[k])]
        if d==e==f==a+b+c and (not d%3 or (h+m+l==4 and min(h,m,l)==0))]
    need(len(one)==74)
    for x,y in product(F,repeat=2):
        if (x,y)!=(A,A):need(offer(one,x,y)==full)
    C=Counter()
    count=0
    pp=Counter()
    for bank in triples(data):
        count+=1
        pp[offer(bank,P,P)]+=1
        for x,y in product(F,repeat=2):
            z=offer(bank,x,y)
            need(sub(T,z))
            C['ordinary']+=1
        for x,y in [(Q,U),(U,Q)]:
            need(sub(U,offer(bank,x,y)))
            C['with Q']+=1
    need(count==6110 and pp==Counter({4194303:6109,4126653:1}))
    print('Ordered representatives',count,'P,P output counts',dict(sorted(pp.items())))
    print('Ordinary pairs',C['ordinary'],'pairs with Q',C['with Q'])
    print('All bank checks passed.')

def main():
    with TemporaryDirectory()as folder:
        folder=Path(folder)
        with ZipFile(companion/'Mixed.zip')as z:
            for f in ['three.cpp','profiles.txt']:
                (folder/f).write_bytes(z.read('links/'+f))
        exe=folder/('bank.exe'if os.name=='nt'else'bank')
        subprocess.run([os.environ.get('CXX','g++'),'-std=c++20','-O3','-march=native',
                       'three.cpp','-o',exe],cwd=folder,check=True)
        q=subprocess.run([exe,'profiles.txt'],cwd=folder,check=True,stdout=subprocess.PIPE)
        verify(q.stdout.decode('ascii'))

if __name__=='__main__':main()
