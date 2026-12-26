"""Compress the ordered 6110 internal bank relations of the three-link note."""
from itertools import product,permutations
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from collections import Counter
import os,subprocess

def need(x):
    if not x:raise ValueError('verification failed')

def bits(x):
    while x:
        y=x&-x
        yield y.bit_length()-1
        x-=y

def signature(row):
    t,w,m,*data=row.split()
    v=list(map(int,data))
    need(len(v)==484 and all(0<=r<2**22 for r in v))
    # Internal length indices 0 and 11 are saturated. The second block has bit 1.
    z=0
    for i,j in product(range(22),repeat=2):
        for k in bits(v[22*i+j]):
            typ=int(i%11!=0)+2*int(j%11!=0)+4*int(k%11!=0)
            b=i//11+2*(j//11)+4*(k//11)
            z|=1<<(8*typ+b)
    need(all((z>>(8*i+j)&1)==(z>>(8*i+7-j)&1)for i,j in product(range(8),range(4))))
    ans=0
    for r in bits(z):
        typ,b=divmod(r,8)
        parity=2*((b^(b>>1))&1)+((b^(b>>2))&1)
        ans|=1<<(4*typ+parity)
    return int(t),w,ans

def permute(z,p):
    y=0
    for r in bits(z):
        t,u=divmod(r,4)
        a=[0,u//2,u%2]
        i,j,k=p
        t1=(t>>i&1)+2*(t>>j&1)+4*(t>>k&1)
        u1=2*(a[i]^a[j])+(a[i]^a[k])
        y|=1<<(4*t1+u1)
    return y

def classes(z):
    rows=[(z>>(4*i))&15 for i in range(8)]
    equal,flex,combined=False,False,False
    for i,j in [(0,1),(0,2),(1,2)]:
        vals=[rows[t]for t in range(8)if (t>>i^t>>j)&1]
        need(len(vals)==4)
        equal|=all(x&1 for x in vals)
        flex|=all(x.bit_count()>=3 for x in vals)
        combined|=all(x.bit_count()>=3 or (x.bit_count()==2 and x&1)for x in vals)
    return equal,flex,combined

def audit(lines):
    data=[signature(l)for l in lines]
    need(len(data)==6110)
    Z=Counter(t for flag,w,t in data)
    initial=set(Z)
    mins=[a for a in Z if not any(b!=a and b&a==b for b in Z)]
    def canonical(x):
        return min(permute(x,p)for p in permutations(range(3)))
    kinds={canonical(x)for x in mins}
    print('Ordered records',len(data),'distinct',len(Z),'minimal',len(mins),'up to port order',len(kinds))
    for s in [data]:
        for i,name in enumerate(['equal bits','flexible','combined']):
            counts=(sum(classes(z)[i] for _,_,z in s),
                    sum(classes(z)[i]for z in initial),
                    sum(classes(z)[i]for z in mins),
                    sum(classes(z)[i]for z in kinds))
            print(name,'records / distinct / minimal / minimal up to order',*counts)
    print('Non-Tait records in the combined class',sum(not f and classes(z)[2]for f,w,z in data))
    rare=[(f,w,z)for f,w,z in data if all(not(z>>(4*i)&15)for i in (0,1,2,4))]
    need(rare)
    print('An obstruction to the opposite-type method',rare[0][1],hex(rare[0][2]))
    need(any(not f and w=='LC`QPW_C?C?F?M'and z==0xfffffff0 for f,w,z in data))
    print('All catalogue checks passed.')

def main():
    here=Path(__file__).resolve().parent
    src=next(d/'Mixed.zip' for d in [here.parent,here.parent.parent/'joint'/'release']if (d/'Mixed.zip').is_file())
    with TemporaryDirectory()as tmp:
        folder=Path(tmp)
        with ZipFile(src)as z:
            for f in ['three.cpp','profiles.txt']:
                (folder/f).write_bytes(z.read('links/'+f))
        exe=folder/('bank.exe'if os.name=='nt'else'bank')
        subprocess.run([os.environ.get('CXX','g++'),'-std=c++20','-O3','-march=native',
                       'three.cpp','-o',exe],cwd=folder,check=True)
        q=subprocess.run([exe,'profiles.txt'],cwd=folder,check=True,stdout=subprocess.PIPE)
        audit(q.stdout.decode('ascii').splitlines())

if __name__=='__main__':main()
