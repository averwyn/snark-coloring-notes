"""Verification of the enlarged two-terminal class. No SAT solver needed."""
from pathlib import Path
import os
import sys
import subprocess
import tempfile
from collections import Counter

BASE=Path(__file__).resolve().parent

def run(*args,cwd=BASE):
    print('Running',*args,flush=True)
    subprocess.run(args,cwd=cwd,check=True)

def matrices(path):
    values=Counter()
    for line in path.read_text(encoding="ascii").splitlines():
        t,label,size,*s=line.split()
        rows=tuple(map(int,s))
        if t not in ('0','1') or len(rows)!=22 or any(x<0 or x>=1<<22 for x in rows):
            raise ValueError("invalid matrix")
        if int(size)!=sum(x.bit_count() for x in rows):
            raise ValueError("invalid cardinality")
        values[int(t),rows]+=1
    if len(values)!=131 or sum(values.values())!=131:
        raise ValueError("expected 131 representatives")
    return values

if __name__=='__main__':
    if sys.argv[1:] not in ([],['--full']):raise SystemExit('python -B run.py [--full]')
    with tempfile.TemporaryDirectory() as d:
        work=Path(d)
        def program(name):
            x=work/(name+'.exe')
            run(os.environ.get('CXX','g++'),'-std=c++20','-O3','-march=native',BASE/(name+'.cpp'),'-o',x)
            return x
        if '--full' in sys.argv:
            encoded=subprocess.run([program('seed5'),'18'],cwd=work,stdout=subprocess.PIPE,check=True)
            if encoded.stdout.decode('ascii').splitlines()!=(BASE/'seed5.txt').read_text('ascii').splitlines():
                raise ValueError('seed mismatch')
            print('Matched all 109 seed rows through order 18',flush=True)
        run(sys.executable,'-B',BASE/'Hcheck.py')
        run(program('kclosure'),BASE/'seed5.txt',BASE/'extra.txt',BASE/'profiles.txt',cwd=work)
        if matrices(work/'finalF.txt')!=matrices(BASE/'profiles.txt'):
            raise ValueError('closure mismatch')
        print("Matched all 131 labelled matrices",flush=True)
