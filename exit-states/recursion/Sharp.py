"""Sharpness of the all-N offer on orders 74+28m. Run alongside Example.py."""
from Example import frame, series, ext, M, W, P
from itertools import product

N, FULL = 4122429, (1<<22)-1
D0 = 'LqGO_WI@?C_H?L'
O0 = 'OqG___GA?H?a?g?a?IOAI'
C0 = 'MSP@@?QCOS@C@Q@D?'

def check_bridgeless(a):
    for v,row in enumerate(a):
        for u in row:
            if v < u:
                seen, todo = {v}, [v]
                while todo:
                    i = todo.pop()
                    for j in a[i]:
                        if j not in seen and {i,j} != {v,u}:
                            seen.add(j)
                            todo.append(j)
                assert len(seen) == len(a)

def main():
    for s,r in ((C0,2),(O0,2),(D0,3)):
        check_bridgeless(frame(s,r,True))
    C,O,D = frame(C0,2),frame(O0,2),frame(D0,3)
    assert (len(C),len(O),len(D)) == (12,32,104)
    CC,CCC = series(C,C),series(series(C,C),C)
    assert ext(CCC) == ext(C)
    print('C exterior sizes for 1,2,3 copies',len(ext(C)),len(ext(CC)),len(ext(CCC)))
    L,R = series(C,O),series(O,C)
    assert len(ext(L)) == len(ext(R)) == 452
    pairs = set(product(range(22),repeat=2))
    aa = set(product((0,21),repeat=2))
    major0, major1 = sum(1<<i for i in range(1,6)),sum(1<<i for i in range(16,21))
    high = FULL - (1<<1) - (1<<16)
    for name,mask in (('P',P),('N',N),('saturated',(1<<21)+1),
                      ('except 1 and 16',high),('majority 0',major0),('majority 1',major1)):
        # All masks tested here are upward closed in capacity at fixed bit and sum.
        I = {(j,k) for i,j,k in D if mask>>i&1}
        first = series(L,I)
        Z = ext(series(first,R))
        output = {k for i,j,k in W if (i,j) in Z}
        offer = set().union(*(M[k] for k in output))
        if mask & ~high:
            assert Z == pairs and len(output) == 22 and len(offer) == 22
        else:
            assert Z == pairs-aa and output == set(range(1,21))
            assert sum(1<<i for i in offer) == (P|N)
        print(name,'D tuples',len(I),'left exterior',len(ext(first)),
              'joint exterior',len(Z),'offer',sum(1<<i for i in offer))

if __name__ == '__main__':
    main()
