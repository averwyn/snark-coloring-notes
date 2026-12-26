"""Profiles supporting the two alternatives in the ring theorem."""
from pathlib import Path
from itertools import product
base=Path(__file__).resolve().parent
def need(x):
    if not x:raise ValueError("row test failed")
def indices(x):
    return [i for i in range(22)if x>>i&1]
def verify(file,n):
    path=next(x/file for x in [base,base.parent/'blocks',base.parent/'release']if (x/file).is_file())
    rows=[tuple(map(int,line.split()[3:]))for line in path.read_text("ascii").splitlines()]
    need(len(rows)==n)
    count=freeperm=three=0
    for m in rows:
        need(len(m)==22)
        # Exterior indices forcing saturated and mixed terminal states.
        ext=((1,0),(11,21))
        def pair(i,j,s):
            return m[ext[0][i]]>>ext[s][j]&1
        # A permutation of types with constant bit parity.
        need(any(all(pair(i,i^p,s)for i in range(2))for p,s in product(range(2),repeat=2)))
        broad=sum(all(pair(i,j,s)for s in range(2))for i,j in product(range(2),repeat=2))
        if broad>=3:count+=1
        if sum(any(pair(i,j,s)for s in range(2))for i,j in product(range(2),repeat=2))>=3:three+=1
        if any(all(pair(i,i^p,s)for i,s in product(range(2),repeat=2))for p in range(2)):freeperm+=1
        # S from the proof of the rooted block theorem. Propagate P.
        target=0
        for i in indices(2063358):target|=m[i]
        need(target&3995577==3995577)
        need(tuple(sum(1<<i for i in range(22)if m[i]>>j&1)for j in range(22))in rows)
    print(file,'permutations and P propagation',n,'three supported',three,'free permutation',freeperm,'three free',count)
if __name__=='__main__':
    for f,n in [('profiles.txt',131),('seed218.txt',218),('a14.txt',134)]:verify(f,n)
