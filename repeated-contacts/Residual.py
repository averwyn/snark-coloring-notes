"""Signed local checks for Residual.md. Python 3.10+."""
from itertools import product
from Zero import path

S=(-1,1)
split=(-1,1)

def check():
    n=0
    for I,D,L in product(S,repeat=3):
        P=I*D*L
        E=-I if D==L==I else I
        edges=(I,-I,-I) if D==L==I else (-I,I,-I) if D!=L else (-I,-I,I)
        assert path([(E,E),(P,),(I,),(D,L)],edges)
        n+=1
    for Q,T,K in product(S,repeat=3):
        assert path([(Q,-Q),(T,T)])
        assert path([(Q,T),(-Q,T)])
        assert path([(K,K),(-K,),split])
        assert path([(Q,Q),(Q,),(Q,Q)])
        assert path([(K,K),(Q,-Q)])
        assert path([(Q,Q),(T,K)],None)==(T!=K)
        n+=6
    for D in S:
        for E,Q,edges in [((-D,-D),-D,(D,D,-D)),(split,D,(-D,D,-D))]:
            assert path([E,(Q,),(-D,),(D,D)],edges)
            n+=1
        assert path([split,(-D,),(D,D)])
        Pmark=D
        assert path([(-D,Pmark),(D,),(-D,),(D,D)],(-D,D,-D))
        assert Pmark!=sum((-D,Pmark,-D))
        for I,J in [(D,D),(D,-D),(-D,D)]:
            E = D if I!=J else -D
            Q=-E
            Nmark=E
            edges=(-E,-D,-D) if I==J else (-E,D,-D)
            assert path([(E,Nmark),(Q,),(D,),(I,J)],edges)
            assert Nmark==sum((E,Nmark,edges[0]))
            n+=1
        n+=2
    print(n,"local signed path and mark checks passed.")

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check()
