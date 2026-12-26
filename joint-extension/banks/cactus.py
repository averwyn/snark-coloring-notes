"""One regeneration verifies the forest, unicyclic, and cactus rules."""
from check import (companion,verify,triples,U,N,M,states,need,bits,product,
                    Counter,TemporaryDirectory,Path,ZipFile,os,subprocess)
from unicycle import check_cycles,signature

def cactus(data):
    # Complementary indices are paired. Only three minimal direct rows remain.
    need(all(any(M[k]&~M[i]==0 for k in (0,3,8,21,18,13)) for i in bits(U)))
    counts=Counter()
    supports=Counter()
    for D in triples(data):
        r,f=signature(D,U)
        need(f.bit_count()>=3 or f in (6,9) or (r==15 and f))
        counts[r,f]+=1
        for x in [0,3,8]:
            available=set()
            for i,j,w in D:
                if M[x]>>i&1:
                    for k in bits(w):
                        available.add((states[j][1]%3!=0,states[k][1]%3!=0))
            need(len(available)>=2)
            supports[x,len(available)]+=1
    def compose(x,y):
        return sum(1<<(2*i+j) for i,j in product(range(2),repeat=2)
               if any(x>>(2*i+h) & y>>(2*h+j) & 1 for h in (0,1)))
    for (r,f),(s,g),p in product(counts,counts,(6,9)):
        free=compose(compose(f,p),s)|compose(compose(r,p),g)
        need(free.bit_count()>=3)
    print('Cactus signatures',dict(sorted(counts.items())))
    print('Conditional support counts',dict(sorted(supports.items())))
    print('All cactus checks passed.')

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
        data=q.stdout.decode('ascii')
        verify(data)
        check_cycles(data)
        cactus(data)
        import sys
        if "--catalogue" in sys.argv:
            sys.path.insert(0, str(companion))
            from plain.catalogue import audit
            audit(data.splitlines())

if __name__=='__main__':main()
