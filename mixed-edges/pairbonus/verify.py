"""Optional extension of paired18 with free middle bits."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'paired18'))
from verify import allowed,need,product
for c in product((0,1),repeat=5):
    if (c[0]==c[1]!=c[2])or(c[4]==c[3]!=c[2]):
        need(allowed(25,(25,25),25,c))
print('Checked either equal end plus the opposite middle bit on row 25.')
