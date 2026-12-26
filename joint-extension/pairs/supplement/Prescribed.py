"""Use the accompanying verify.py in a sibling directory named release."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'release'))
from verify import verify_chains, allows, product, sat, check, mixed, states
T=verify_chains()
for i in sat:
    check(allows(T[3],i,21-i))
    for j in mixed:
        if states[i][0]!=states[j][0] or states[j][2]>=3:
            check(allows(T[4],i,j))
        check(allows(T[3],i,j) and allows(T[5],i,j))
print('All prescribed-saturation checks passed.')
