from itertools import product, combinations
from collections import Counter

g6='Y?hW@eOGGC?A_AO?????W?????y????G??@@??Gg?AO???X?_G???a?_'

def graph(w):
    n=ord(w[0])-63
    bits=''.join(format(ord(c)-63,'06b') for c in w[1:])
    a=[set() for _ in range(n)]
    for (x,y),c in zip(((x,y) for y in range(n) for x in range(y)),bits):
        if c=='1':a[x].add(y);a[y].add(x)
    return a

def verified(a):
    V=set(range(len(a)))
    E={(x,y) for x in V for y in a[x] if x<y}
    assert all(len(a[x])==3 for x in V)
    assert all(not a[x]&a[y] for x,y in E)
    for x,y in E:
        marked={x}; pending=[x]
        while pending:
            u=pending.pop()
            for t in a[u]-marked:
                if (u,t)!=(x,y):
                    marked.add(t);pending.append(t)
        assert marked==V
    # A Tait colouring would have an even complementary 2-factor.
    def pm(rem,f):
        if not rem:
            yield f;return
        x=min(rem)
        for y in a[x]&rem:
            yield from pm(rem-{x,y},f|{x:y,y:x})
    freq=Counter()
    for f in pm(V,{}):
        rem=set(V); lengths=[]
        while rem:
            start=min(rem); v=start; p=f[v]; k=0
            while True:
                rem.remove(v);k+=1
                w=min(a[v]-{p,f[v]}); p,v=v,w
                if v==start:break
            lengths.append(k)
        freq[tuple(sorted(lengths))]+=1
        assert any(k%2==1 for k in lengths)
    return sorted(E),freq

def all_sets(a,rem,chosen=()):
    if not rem:
        yield chosen;return
    x=min(rem)
    yield from all_sets(a,rem-{x},chosen)
    yield from all_sets(a,rem-{x}-a[x],chosen+(x,))

def constraints(a,S):
    out=[];rem=set(range(len(a)))-set(S)
    if any(not a[x]&set(S) for x in rem):return None
    while rem:
        x=min(rem,key=lambda t:(len(a[t]&rem),t))
        cycle=len(a[x]&rem)==2
        links=[]; path=[]
        while True:
            rem.remove(x)
            path.append(x)
            links.extend((s,(len(path)-1)%2) for s in sorted(a[x]&set(S)))
            if not a[x]&rem:break
            x=min(a[x]&rem)
        assert not cycle or len(path)%2==0
        out.append((path,links,cycle))
    return out

def valid(a,S,full=False):
    c=constraints(a,S)
    if c is None:return
    def check(link,cycle):
        k=sum(color[s]^b for s,b in link)
        return min(k,len(link)-k)==(0 if cycle else 1)
    count=[0]*(len(c)+1)
    for values in product([0,1],repeat=len(S)-1):
        color=dict(zip(S,(0,)+values))
        bad=[i for i,(_,link,cy) in enumerate(c) if not check(link,cy)]
        count[len(bad)]+=1
        if not bad:return color
    if full: print('Failed constraints count distribution (modulo complementation)',count)

if __name__=='__main__':
    a=graph(g6)
    E,pm=verified(a)
    print('Graph6',g6,'\nEdges',E,'\nComplementary 2-factors',pm)
    I=list(all_sets(a,set(range(len(a)))))
    print('Independent set counts',sorted(Counter(map(len,I)).items()))
    alpha=max(map(len,I))
    for S in I:
        if len(S)==alpha:
            print('Maximum S',S)
            for p,L,c in constraints(a,S):print(' ',p,L,c)
            assert not valid(a,S,True)
    for S in I:
        if len(S)==alpha-1 and (w:=valid(a,S)):
            print('Successful maximal S',S,w)
            for p,L,c in constraints(a,S):print(' ',p,L,c)
            break
    else:raise AssertionError
