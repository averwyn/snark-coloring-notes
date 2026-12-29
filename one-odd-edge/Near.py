"""Local word checks and two bridge examples for Near.md.

Use python -B Near.py alongside OneEdge.py.
"""
from itertools import product
from OneEdge import BITS, complete, forward, nae, path, piece, reverse


def near_edges():
    tested = 0
    for v,p,q,s,d,eta in product(BITS, repeat=6):
        t = 1 ^ v ^ p ^ q
        rows = (v ^ p ^ q ^ s) == eta or (v ^ p ^ q ^ d) == eta
        assert rows == nae((s,d,t ^ eta))
        assert path(((t,v),(p,q)), (None,None))
        tested += 1
    print("One-row choices:", tested)


def path_choices():
    checked = 0
    for a,b,t in product(BITS, repeat=3):
        if a == b == t:
            free = (t,t)
        elif a == b:
            free = (0,1)
        else:
            free = (1-t,1-t)
        for typ in (None,"P","N"):
            assert path(((a,b),(t,),free), (typ,None,None))
            assert path((free,(t,),(a,b)), (None,None,typ))
            checked += 2
    print("Free-pair word choices:",checked)


def bridge_graph(sign):
    # u=y, v is vertex 7 in the second piece.
    u,x,r,a = 0,1,2,3
    g=[set() for _ in range(4)]
    def edge(i,j):
        assert i != j and j not in g[i]
        g[i].add(j)
        g[j].add(i)
    def vertex():
        g.append(set())
        return len(g)-1
    def add_piece(epsilon):
        lines,idx = piece(epsilon)
        b=[vertex() for _ in range(len(lines)+1)]
        t=[vertex() for _ in lines]
        for w,row in zip(t,lines):
            for z in row:
                edge(w,b[z])
        return t,tuple(b[z] for z in idx)
    tc,(s,d,p) = add_piece(1)
    td,(v,q,mark) = add_piece(sign)
    for i,j in ((r,x),(r,u),(u,a),(x,s),(x,d),(p,a),(u,v),(a,q)):
        edge(i,j)
    assert s==p and mark==v
    def scan(delete_r=False, skip=None):
        color = {u:0}
        todo = [u]
        bip=True
        for i in todo:
            for j in g[i]:
                if (delete_r and j==r) or {i,j}==skip:
                    continue
                if j not in color:
                    color[j]=1-color[i]
                    todo.append(j)
                if color[i]==color[j]:
                    bip=False
        assert len(todo)==len(g)-int(delete_r)
        return bip, color[x] != color[u]
    assert scan(True,{u,v}) == (True,True)
    assert not scan(True)[0]
    for i,row in enumerate(g):
        assert len(row) in (2,3)
        for j in row:
            if i<j:
                assert not row & g[j]
                scan(skip={i,j})
    return g,tc,td,s,d,p,v,q,mark


def bridge_checks():
    for sign in (-1,1):
        g,tc,td,s,d,p,v,q,mark = bridge_graph(sign)
        lines,idx = piece(1)
        other = piece(sign)[1]
        eta = int(sign==1)
        for c,dt in product(forward(1),forward(sign)):
            V,Q,_ = [dt[i] for i in other]
            S,D,P = [c[i] for i in idx]
            assert V ^ P ^ Q ^ S != eta and V ^ P ^ Q ^ D != eta
        # Reversing C with S=T obliges both positions except P to equal X.
        sol = {}
        for bits in product(BITS, repeat=len(tc)):
            positions = [[z for line,z in zip(lines,bits) if i in line]
                         for i in range(len(tc)+1)]
            if any(not nae(row) for row in positions if len(row)==3):
                continue
            for X in BITS:
                left = positions[7]+[X]
                if not nae(positions[8]+[X]):
                    continue
                assert left==[X,X]
                sol[X] = bits
        assert len(sol)==2
        for U in BITS:
            choices = [(row,otherpair) for row,otherpair in reverse(sign,0,U)
                       if otherpair != (1-U,1-U)]
            assert choices
            row,otherpair = choices[0]
            X = U if otherpair==(U,U) else 1-U
            sat={0:U,1:X,**dict(zip(tc,sol[X])),**dict(zip(td,row))}
            for tag in "PN":
                assert complete(g,sat,(2,{mark:tag}))
        print("Bridge example of order", len(g), "blocks both rows for XOR",eta,
              "and admits saturated terminals.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    near_edges()
    path_choices()
    bridge_checks()
