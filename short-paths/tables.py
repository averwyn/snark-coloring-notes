"""Regenerate all local tables appearing in the proof, independently of SAT."""
from build import *

def ublock():
    # Put the two terminals first, without otherwise changing adjacency.
    v=[26,27]+list(range(26))
    return 28,norm((v.index(x),v.index(y)) for x,y in short(1)[1] if y<28)

def check(t):
    block=ublock() if t=='U' else atom(t)
    n,e=block
    g=verify_graph(n,e,True)
    require(g==(4 if t in 'UFW' else 5))
    rows=profiles(block)
    expect={'A':52,'B':16,'C':20,'P':24,'U':416,'F':640}
    require(sum(rows.values())==expect[t])
    print(t,'order',n,'girth',g,'normalized assignments',sum(rows.values()),'profiles',len(rows))
    print(' '.join(show(s)+'('+str(rows[s])+')' for s in sorted(rows)),flush=True)

    def N(x):return x[1]==x[0]+1
    def S(x):return x[1] in (0,3)
    def R(x):return not S(x) and (x[2]>=2 or N(x))
    def sat_or_neutral(x):return S(x) or N(x)
    for (x,y),tied in rows:
        for a,b in [(x,y),(y,x)]:
            if t in 'CU':
                require(S(a)==S(b))
                if t=='C':require(sat_or_neutral(a) and (S(a) or a[2]>=2))
                if t=='U':require(sat_or_neutral(a) or a[2]>=3)
            if t=='A':
                require(S(a) or R(a))
                if S(a):require(N(b) and b[2]==4)
                if a[2]!=4:require(R(b))
            if t=='B':
                if S(a):require(N(b) and b[2]==3)
                if not S(a) and not S(b):
                    require(tied and a[2]==b[2]==2 and (N(a) or N(b)))
            if t=='F':require(R(a))
            if t=='P':require(R(a) or R(b))

if __name__=='__main__':
    # A cubic graph of order ten and girth five is the Petersen graph.
    require(verify_graph(10,norm(Z+[(0,1),(2,3)]))==5)
    require(verify_graph(10,norm(atom('P')[1]+[(0,1)]))==5)
    for t in 'CUABPF':check(t)
    for graph,g in [(short(1),4),(ring(0),4),(many([1]),5),(many([1,2]),5)]:
        require(verify_graph(*graph)==g)
        print('graph',graph[0],'simple, connected, cubic, bridgeless, girth',g)
