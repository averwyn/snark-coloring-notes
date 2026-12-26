"""Verify the order-20 port tests and induced-matching Petersen extension."""
import os,subprocess,sys,tempfile
from pathlib import Path
base=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as work:
    exe=Path(work)/'enumerate.exe'
    subprocess.run([os.environ.get('CXX','g++'),'-std=c++20','-O3','-march=native',base/'twenty.cpp','-o',exe],check=True)
    t=subprocess.run([exe],stdout=subprocess.PIPE,check=True).stdout.decode('ascii').splitlines()
    print(*t,sep='\n',flush=True)
    if t!=(base/'expected.txt').read_text('ascii').splitlines():
        raise ValueError('enumeration mismatch')
for name in ('Hcheck','templates'):
    subprocess.run([sys.executable,'-B',base/(name+'.py')],check=True)
print('Order-20 extension checks passed')
