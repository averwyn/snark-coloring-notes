"""Reproduce the finite parts using Python and, for --full, GNU C++20."""
import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parent
DIRECT=[
    ('Paths.py','paths.txt'),
    ('Check19.py','check19.txt'),
    ('Check.py','check.txt'), ('links/Examples.py','links/examples.txt'),
    ('links/Common.py','links/common.txt'), ('links/runs.py','links/runs.txt'),
    ('switch/phase.py','switch/phase.txt'), ('switch/splits.py','switch/splits.txt'),
    ('global/TwoSides.py','global/twosides.txt'), ('global/Polynomial.py','global/polynomial.txt'),
    ('global/Routing.py','global/routing.txt')]
LONG=[
    ('Small.cpp','small.txt',['16']), ('Two.cpp','two.txt',['20']),
    ('Three.cpp','three.txt',['19']),
    ('Both.cpp','both.txt',['14','4','2']), ('Minority.cpp','minority.txt',['14','4','2']),
    ('Kernels.cpp','kernels.txt',['8']), ('links/Theta.cpp','links/verified.txt',[]),
    ('links/Descent.cpp','links/descent.txt',[])]
def read(f):
    return (ROOT/f).read_text(encoding='utf-8-sig').splitlines()
def run(src,record,cmd):
    print('== '+src,flush=True)
    p=subprocess.run(cmd,check=True,cwd=(ROOT/src).parent,stdout=subprocess.PIPE,
                     encoding='utf-8',text=True)
    lines=p.stdout.splitlines()
    print(*lines,sep='\n',flush=True)
    if lines!=read(record):raise ValueError('Output differs from '+record)
def main():
    if not __debug__ or os.environ.get('PYTHONOPTIMIZE','0') not in ('0',''):
        raise RuntimeError('Run with Python assertions enabled.')
    parser=argparse.ArgumentParser()
    parser.add_argument('--full',action='store_true')
    args=parser.parse_args()
    if (ROOT/'SHA256SUMS').is_file():
        lines=read('SHA256SUMS')
        for s in lines:
            digest,file=s.split('  ',1)
            if hashlib.sha256((ROOT/file).read_bytes()).hexdigest()!=digest:raise ValueError(file)
        print('Manifest matches',len(lines),'files.',flush=True)
    for src,record in DIRECT:
        run(src,record,[sys.executable,'-B',Path(src).name])
    print('All Python checks passed.',flush=True)
    if args.full:
        with tempfile.TemporaryDirectory() as temp:
            for src,record,argv in LONG:
                exe=Path(temp).resolve()/(Path(src).stem+('.exe' if os.name=='nt' else ''))
                subprocess.run([os.environ.get('CXX','g++'),'-O3','-std=c++20',ROOT/src,'-o',exe],check=True)
                run(src,record,[exe,*argv])
        print('All GNU C++20 checks passed.',flush=True)
if __name__=='__main__':main()
