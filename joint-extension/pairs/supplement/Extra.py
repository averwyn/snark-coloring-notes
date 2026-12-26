"""Place the accompanying verify.py in a sibling directory named release."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'release'))
from verify import verify_chains, allows, product, sat, check, N, P, Q, out, M, image, states
T = verify_chains()
for k in (5,6):
    check(all(allows(T[k], i, j) for i,j in product(sat,N)))
for x,y in [(P,P),(P,Q),(Q,Q)]:
    r=image(out(x,y),M)
    lower=1 if x==y==Q else 3
    check(all(r>>j&1 for j in N if j in sat or states[j][2]>=lower))
print('Preliminary saturation and charged leaf checks passed.')
