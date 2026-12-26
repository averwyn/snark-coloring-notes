"""Independent direct certificate for the 56-vertex six-port example."""
if not __debug__:
    raise RuntimeError('Keep assertions enabled')
def decode(s,offset):
    edges=[]
    j=0
    for v in range(ord(s[0])-63):
        for u in range(v):
            if (ord(s[1+j//6])-63)>>(5-j%6)&1:
                edges.append((offset+u,offset+v))
            j+=1
    return edges

O='OqG___GA?H?a?g?a?IOAI'
E=decode('GQ`@_[',0)+decode(O,8)+decode(O,24)+decode('O]GWOGA?_A?G?I?H?BG?k',40)
E.extend([(0,40),(1,41),(2,8),(3,9),(4,24),(5,25)])
w='011101110100000010011101111110110010011100010110000111110101011101111100100101100111'
V=range(56)
assert len(E)==len(w)==len(set(E))==84
A=[set()for _ in V]
D=[0]*56
for (u,v),b in zip(E,map(int,w)):
    assert 0<=u<v<56
    A[u].add(v);A[v].add(u)
    D[u]+=b;D[v]+=b
assert all(len(r)==3 for r in A)
assert all(not A[x]&A[y]and D[x]!=D[y] for x,y in E)
for x,y in E:
    visited={0};q=[0]
    for u in q:
        for v in A[u]:
            if {u,v}!={x,y} and v not in visited:
                visited.add(v);q.append(v)
    assert len(q)==56
mixed={v for v in V if D[v]%3}
assert all(len(A[v]&mixed)<=1 for v in mixed)
# A Tait coloring of the whole graph restricts to a proper coloring of the last 16-vertex piece.
used=[0]*56
def tait(todo):
    if not todo:return True
    x,y=max(todo,key=lambda e:(used[e[0]]|used[e[1]]).bit_count())
    for color in [1,2,4]:
        if color&(used[x]|used[y]):continue
        used[x]|=color;used[y]|=color
        if tait(todo-{(x,y)}):return True
        used[x]^=color;used[y]^=color
    return False
assert not tait({e for e in E if e[0]>=40})
print('Simple connected bridgeless triangle-free non-Tait cubic graph on 56 vertices.')
print('The displayed edge bits certify mixed paths of order at most two.')
