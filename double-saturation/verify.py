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
    ('Six.py','six.txt'),
    ('bipartite/Bipartite.py','bipartite/bipartite.txt'),
    ('bipartite/NearMarks.py','bipartite/near.txt'),
    ('bipartite/K.py','bipartite/k.txt'),
    ('bipartite/AuditK.py','bipartite/auditk.txt'),
    ('bipartite/Audit.py','bipartite/audit.txt'),
    ('bipartite/AuditThreeContacts.py','bipartite/auditthree.txt'),
    ('Transfer.py','transfer.txt'),
    ('side/TwoSides.py','side/twosides.txt'),
    ('side/Petersen.py','side/petersen.txt'),
    ('side/Rank.py','side/rank.txt')]
LONG=[
    ('Relay.cpp','relay.txt',['8','4']),
    ('corridor/Corridor.cpp','corridor/corridor.txt',[]),
    ('corridor/Universal.cpp','corridor/universal.txt',[])]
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
    # The coefficient list in the typeset manuscript and that of K.md must agree.
    import re
    paper=' '.join(read('Double.tex'))
    note=' '.join(read('bipartite/K.md'))
    a=re.search(r'\\begin\{verbatim\}(.*?)\\end\{verbatim\}',paper).group(1)
    b=note.split('~~~')[1]
    assert re.findall('-?[0-9]+',a)==re.findall('-?[0-9]+',b)
    assert len(re.findall('-?[0-9]+',a))==32
    for src,record in DIRECT:
        run(src,record,[sys.executable,'-B',Path(src).name])
    print('All Python checks passed.',flush=True)
    if args.full:
        with tempfile.TemporaryDirectory() as temp:
            for src,record,argv in LONG:
                exe=Path(temp).resolve()/(Path(src).stem+('.exe' if os.name=='nt' else ''))
                subprocess.run([os.environ.get('CXX','g++'),'-O3','-std=c++20','-pthread',ROOT/src,'-o',exe],check=True)
                run(src,record,[exe,*argv])
        print('All GNU C++20 checks passed.',flush=True)
if __name__=='__main__':main()
