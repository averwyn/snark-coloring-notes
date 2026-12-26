"""Explicit periodic P5 witnesses. All edge orders within a part are lexicographic."""
from build import *

U='00000000011110111101010001000100110111111'
V='10101010011100011100011000110011010111000'
F='01010101111110000010110100010111111110011111000111000101'
B='11011001001100111100100'
P='11000011010100'
L='10100110110011000011011'
K='01011000111000011011010111110101110001100110101110001001110000100101110110100101110000001111101000011010110101110000100011011110110100100000000'
J='11010111100000010011001000110110111101101001000000001110001111000000101010001111000000100110010001110000000100101101111111100110110011000011011'
Y='11001010110011'

def pattern(f,i):
    if f is short:return [(28,U)]+[(28,V)]*i
    if f is ring:return [(38,F)]+[(16,B),(10,P)]*(i+1)+[(16,L)]
    if f is longring:return pattern(many,[i])
    if f is many:return [(96,K),(96,J)]*len(i)+[(10,Y)]*sum(i)
    raise ValueError()

def make(f,i,report=False):
    n,E=f(i)
    values={}
    j=0
    for length,bits in pattern(f,i):
        subset=[e for e in E if j<=e[0]<e[1]<j+length]
        require(len(bits)==len(subset))
        values.update(zip(subset,map(int,bits)))
        j+=length
    require(j==n)
    for e in E:
        if e not in values:values[e]=int(f in (longring,many))
    b=[values[e] for e in E]
    d,cs=labels(n,E,b,bound=5)
    require(max(map(len,cs))==5)
    if f in (short,ring):require(sum(len(c)==5 for c in cs)==1)
    if f is short and i==1:
        S={0,1,2,3,8,13,15,16,17,24,25,31,32,34,35,41,42,43,49,50,52,55}
        require(S=={x for x in range(n) if d[x] in (0,3)})
        require(Counter(map(len,cs))=={1:5,2:7,3:2,4:1,5:1})
        require({11,14,20,21,19} in cs)
        R=S-{16}|{14}
        a=adjacency(n,E)
        require(all(not a[v]&R for v in R))
        cmp=list(parts(a,set(range(n))-R))
        require(Counter(map(len,cmp))=={1:5,2:6,3:3,4:2})
        for c in cmp:
            degrees=[len(a[v]&c) for v in c]
            require(max(degrees)<=2 and sum(degrees)==2*len(c)-2)
    if f in (longring,many):
        count=1 if f is longring else len(i)
        require([sorted(c) for c in cs if len(c)==5]==
                [[192*t+v for v in (3,7,18,19,34)] for t in range(count)])
    if report:
        print(f.__name__,i,n,'mixed component orders and multiplicities',sorted(Counter(map(len,cs)).items()))
        j=0
        for m,w in pattern(f,i):
            ext=[e for e in E if (j<=e[0]<j+m)!=(j<=e[1]<j+m)]
            require(len(ext)==2)
            loc=sorted((u-j,values[e]) for e in ext for u in e if j<=u<j+m)
            a,c=loc[0];z,t=loc[1]
            pos=[a,z]+[k for k in range(m) if k not in (a,z)]
            sub={tuple(sorted((pos.index(u-j),pos.index(v-j)))):values[u,v] for u,v in E if j<=u<v<j+m}
            s=labels(m,sorted(sub),[sub[e] for e in sorted(sub)],c,t,5)
            print('  part',j,'order',m,'ports',a,z,show(s))
            j+=m
    return ''.join(map(str,b))

if __name__=='__main__':
    import sys
    if sys.argv[1:2]==['many']:
        print(make(many,list(map(int,sys.argv[2:]))))
    elif len(sys.argv)==3:
        print(make(dict(short=short,square=ring,girth5=longring)[sys.argv[1]],int(sys.argv[2])))
    else:
        for f,i in [(short,1),(ring,0),(longring,1)]:
            for k in range(i,i+9):
                word=make(f,k,k==i+1)
                if k==i:
                    print('P5 witness, order',f(i)[0],word)
                    require(Path(f'G{f(i)[0]}.bits').read_text('ascii').strip()==word)
        for sizes in ([1,1],[1,3,2],[2,4,1,3],[1]*10):
            make(many,sizes)
            print('chain sizes',sizes,'checked, exactly',len(sizes),'five-vertex paths')
