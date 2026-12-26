"""Verify the forest and unicyclic bank rules from one enumeration."""
from check import (companion,verify,triples,force,A,B,U,J,Q,P,F,N,states,M,sub,
                    need,bits,product,Counter,TemporaryDirectory,Path,ZipFile,os,subprocess)

def signature(D,x):
    # bit (2*i+j) of supported/free refers to the ordered S/M pair i,j
    z=0
    for i,j,w in D:
        if not x>>i&1:continue
        for k in bits(w):
            a=int(states[j][1]%3!=0)
            b=int(states[k][1]%3!=0)
            parity=states[j][0]^states[k][0]
            z|=1<<(2*(2*a+b)+parity)
    support=sum(1<<v for v in range(4)if (z>>(2*v))&3)
    free=sum(1<<v for v in range(4)if (z>>(2*v))&3==3)
    return support,free

def check_cycles(data):
    # Only the first position is restricted in a bank, the other two lie on the cycle.
    counters={x:Counter()for x in F+[Q]}
    for D in triples(data):
        for x,L in counters.items():
            s,f=signature(D,x)
            need((s&6)==6 or (s&9)==9)
            if x!=Q:need(s.bit_count()>=3 and f)
            if x in [U,J]:need(s==15 or f.bit_count()>=2)
            L[s.bit_count(),f.bit_count()]+=1
    for x,L in counters.items():
        need(sum(L.values())==6110)
        print('One input',x,'(supported,free)',dict(sorted(L.items())))
    print('All unicyclic checks passed.')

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

if __name__=='__main__':main()
