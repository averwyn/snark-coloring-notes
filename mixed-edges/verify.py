"""Recheck the mixed-edge results. See README.md for the scope of each mode."""
from pathlib import Path
import os, sys, tempfile, subprocess, zipfile
root=Path(__file__).resolve().parent
def need(ok,why):
    if not ok:raise ValueError(why)
def call(*args,stdout=None):
    subprocess.run(args,cwd=root,check=True,stdout=stdout)
def py(script,*args):
    print('Checking',script,*args,flush=True)
    call(sys.executable,'-B',script,*args)
def build(source,folder):
    out=folder/(Path(source).stem+'.exe')
    call(os.environ.get('CXX','g++'),'-O3','-std=c++20','-march=native',source,'-o',out)
    return out
def same(path,*args):
    p=subprocess.run(args,cwd=root,capture_output=True,check=True)
    need(p.stdout.decode('ascii').splitlines()==(root/path).read_text('ascii').splitlines(),path)
    print('Reproduced',path,flush=True)
def verify():
    args=sys.argv[1:]
    need(args in ([],['--python-only'],['--extra'],['--full']),'choose a single mode')
    pure='--python-only' in args
    full='--full' in args
    extra=full or '--extra' in args
    for a,b in [('seed/seed218.txt','induced/fullseeds/seed218.txt'),
                ('profiles.txt','links/profiles.txt'),
                ('seed/seed218.txt','paired18/seed218.txt'),
                ('seed/seed218.txt','matching14/seed218.txt'),
                ('seed/seed5.txt','matching14/seed5.txt'),
                ('seed/seed5.txt','induced/fullseeds/seed5.txt'),
                ('induced/a14.txt','matching14/a14.txt')]:
        need((root/a).read_text('ascii').splitlines()==(root/b).read_text('ascii').splitlines(),a)
    with zipfile.ZipFile(root/'Capacity.zip') as z:
        need(z.testzip() is None and z.read('profiles.txt').decode('ascii').splitlines()==
             (root/'profiles.txt').read_text('ascii').splitlines(),'previous table')
    py('check.py')
    py('strong.py')
    py('cover.py')
    py('cuts/Splices.py')
    py('cuts/Chain.py')
    py('cuts/ChainBits.py')
    py('cuts/ChainIndex.py')
    py('cuts/Twists.py')
    py('cuts/Bridges.py')
    py('links/odd.py')
    py('limits/six.py','seed/seed218.txt')
    py('matching14/verify.py',*(['--python-only'] if pure else []))
    py('runs.py')
    py('chains.py')
    py('paired18/verify.py')
    if pure:py('induced/fullseeds/check.py','seed/seed218.txt')
    else:
        with tempfile.TemporaryDirectory() as d:
            tmp=Path(d)
            same('cycles.txt',build('cycles.cpp',tmp))
            same('limits/uncovered.txt',build('limits/pairs18.cpp',tmp),'seed/seed218.txt')
            py('induced/verify.py',*(['--full'] if full else []))
            if extra:py('links/run.py')
            if full:same('projected.txt',build('offer.cpp',tmp),'4','20')
    print('All requested mixed-edge checks passed.',flush=True)
if __name__=='__main__':verify()
