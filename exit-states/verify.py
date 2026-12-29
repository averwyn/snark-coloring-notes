"""Rebuild finite checks. Python 3.10+, standard library and optional GNU C++20."""
import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parent
def check(ok,why):
    if not ok:raise RuntimeError(why)
def run(folder,command):
    p=subprocess.run([str(x) for x in command],cwd=ROOT/folder,check=True,
                     stdout=subprocess.PIPE,text=True,encoding="utf-8")
    return p.stdout.splitlines()
def main():
    if not __debug__:raise RuntimeError("Enable assertions.")
    ap=argparse.ArgumentParser()
    group=ap.add_mutually_exclusive_group()
    group.add_argument('--python-only',action='store_true')
    group.add_argument('--full',action='store_true')
    a=ap.parse_args()
    manifest=ROOT/'SHA256SUMS'
    if manifest.is_file():
        lines=manifest.read_text(encoding='utf-8').splitlines()
        for line in lines:
            digest,path=line.split('  ',1)
            check(hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==digest,path)
        print("Manifest matches",len(lines),"files.",flush=True)
    for sub,name in [('local','Normal'),('local','Sixty'),('local','Frontier'),
                     ('recursion','Example'),('recursion','Sharp'),
                     ('rank','DensityCheck'),('triples','Eleven'),('triples','Reverse')]:
        print(f'== {sub}/{name}.py',flush=True)
        for row in run(sub,[sys.executable,'-B',name+'.py']):print(row)
    print("All Python checks passed.",flush=True)
    if a.python_only:return
    with tempfile.TemporaryDirectory()as tmp:
        def build(sub,name):
            print(f'== {sub}/{name}.cpp',flush=True)
            fn=Path(tmp).resolve()/(name+'.exe' if os.name=='nt' else name)
            run(sub,[os.getenv('CXX','g++'),'-O3','-std=c++20',name+'.cpp','-o',fn])
            return fn
        exe=build('local','rup')
        for word,expected in [('zero',5867),('isolated',269),('saturated',7051)]:
            out=run('local',[exe,word+'.cnf',word+'.rup'])
            check(out[-1].endswith(f'{expected} RUP additions through empty clause'),word)
            print(word,out[-1],flush=True)
        if a.full:
            for sub,name,record,params in [('triples','GuardTriples','run.txt',[]),
                    ('triples','GuardRepair','repair.txt',[]),
                    ('triples','GuardTips','tips.txt',[]),
                    ('recursion','Marked','verified.txt',['--full'])]:
                out=run(sub,[build(sub,name)]+params)
                ref=(ROOT/sub/record).read_text(encoding='utf-8-sig').splitlines()
                check(out==ref,record+' differs from the archived record')
                print(*out,sep='\n',flush=True)
    print("All requested checks passed.",flush=True)
if __name__=='__main__':main()
