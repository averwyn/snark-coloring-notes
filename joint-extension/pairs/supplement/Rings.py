"""Place the accompanying verify.py in a sibling directory named release."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'release'))
from verify import verify_chains, allows, product, sat, check, mixed, P, Q, out, M, image, states
T=verify_chains()
X=image(out(P,Q),M)
check(X==3729201)
def adequate(i):
    b,d,h=states[i]
    return h>=3 or h==2 and (b,d)in {(0,2),(1,1)}
check(all(adequate(i)for i in mixed if X>>i&1))
check(all(adequate(i)for i,s in product(mixed,sat)if allows(T[2],i,s)))
z=out(X,(1<<22)-1)
check(all(states[i][2]<=2 for i in mixed if z>>i&1))
check(all(not allows(M,i,j) for i,j in product(mixed,repeat=2)
          if z>>i&z>>j&1))
check(all(not allows(M,i,j)for i,j in product(sat,repeat=2)))
print('All odd-ring obstruction checks passed.')
