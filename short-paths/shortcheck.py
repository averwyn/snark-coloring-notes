"""Small second calculation for G_r. No imports from the other proof files.
All free edges are enumerated as bit masks. Assemble U in two steps.
"""
from collections import Counter

C='02 03 14 15 26 27 38 39 4a 4b 5c 5d 68 6a 79 7c 8b 9d ac bd'
W='02 03 14 15 26 27 38 39 46 4a 58 5b 68 79 7a 9b ab'
Z='04 05 16 17 24 26 35 37 48 59 69 78 89'
T='01 02 13 24 25 34 35'

def check(b):
    if not b:raise ValueError('incorrect count or invalid attachment')

def extended(table):
    if table is None:
        yield None,1
        return
    for key,count in table.items():
        check(key[3]=='/')
        p=[(int(k[0]),int(k[1]),int(k[2])) for k in key.split('/')]
        yield p,count
        yield [(1-c,3-d,t) for c,d,t in p],count

def count(n,edges,ports,child=None):
    E=[tuple(int(i,16) for i in w) for w in edges.split()]
    mask=[0]*n
    for j,(x,y) in enumerate(E,1):
        mask[x]|=1<<j
        mask[y]|=1<<j
    a,b=ports
    mask[b]|=1
    out=Counter()
    for p,mult in extended(child):
        for word in range(1<<(1+len(E))):
            d=[(word&m).bit_count() for m in mask]
            if p:
                d[0]+=p[0][0]
                d[1]+=p[1][0]
                if d[0]==p[0][1] or d[1]==p[1][1]:continue
            if any(d[x]==d[y] for x,y in E):continue
            mixed={x for x in range(n) if 0<d[x]<3}
            H={x:set() for x in mixed}
            for x,y in E:
                if x in H and y in H:
                    H[x].add(y)
                    H[y].add(x)
            # The two input paths, if present, are distinct. Append actual
            # dummy paths to each mixed socket. Appending four is too long
            # in all cases, including a blocked port at an interior vertex.
            if p:
                for x,(_,_,t) in enumerate(p):
                    if x not in H:continue
                    for _ in range(t):
                        H[x].add(n+len(H))
                        y=n+len(H)
                        H[y]={x}
                        x=y
            if any(len(h)>2 for h in H.values()):continue
            comp={}
            for x in H:
                if x in comp:continue
                seen={x}
                stack=[x]
                while stack:
                    for y in H[stack.pop()]-seen:
                        stack.append(y)
                        seen.add(y)
                if len(seen)>4 or all(len(H[y])==2 for y in seen):break
                for y in seen:comp[y]=seen
            else:
                def token(x,c):
                    t=4 if len(H.get(x,()))==2 else len(comp.get(x,()))
                    return f'{c}{d[x]}{t}'
                sep='-' if b in comp.get(a,()) else '/'
                out[token(a,0)+sep+token(b,word&1)]+=mult
    return out

def verify(name,q,expected):
    check(dict(q)==dict(zip(expected.split()[::2],map(int,expected.split()[1::2]))))
    print(name,sum(q.values()),sorted(q.items()),flush=True)

if __name__=='__main__':
    verify('C',count(14,C,(0,1)),'000/000 2 000/130 2 012/014 4 012/124 4 014/012 4 014/122 4')
    w=count(12,W,(0,1))
    verify('W',w,'000/000 4 000/122 4 012/130 4')
    z=count(10,Z,(2,3),w)
    verify('Z with W',z,'011/021 16 011/111 16 013/013 24 021/011 16 021/121 16 023/023 8')
    u=count(6,T,(4,5),z)
    verify('U',u,'000/000 32 000/130 64 011/011 64 011/121 64 013-013 32 013-113 80 023-123 80')
