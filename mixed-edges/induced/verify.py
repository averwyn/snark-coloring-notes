"""Verifier for induced matchings of unexpanded core edges."""
from pathlib import Path
import sys,os,tempfile,subprocess
base=Path(__file__).resolve().parent
seed=base/'fullseeds'

def run(*args,stdout=None):
    return subprocess.run(args,cwd=base,stdout=stdout,check=True)

def write_result(path,*args):
    with path.open('wb') as f:
        run(*args,stdout=f)

def compare(expected,actual):
    if expected.read_text('ascii').splitlines()!=actual.read_text('ascii').splitlines():
        raise ValueError('Mismatched recomputation against '+expected.name)

def verify(full):
    with tempfile.TemporaryDirectory() as name:
        tmp=Path(name)
        def build(source):
            out=tmp/(source.stem+'.exe')
            run(os.environ.get('CXX','g++'),'-std=c++20','-O3',source,'-o',out)
            return out
        generator=build(seed/'seed5.cpp')
        export=build(base/'export.cpp')
        verifier=build(base/'pairs.cpp')
        s=tmp/'s14.txt'
        write_result(s,generator,'14')
        a=tmp/'a14.txt'
        write_result(a,export,s)
        compare(base/'a14.txt',a)
        original=seed/'seed5.txt'
        if full:
            original=tmp/'s18.txt'
            write_result(original,generator,'18')
            compare(seed/'seed5.txt',original)
        b=tmp/'a18.txt'
        write_result(b,export,original)
        compare(seed/'seed218.txt',b)
        run(sys.executable,'-B',seed/'check.py',b)
        run(verifier,b,a)
    print('Induced-matching checks passed.')

if __name__=='__main__':
    if sys.argv[1:] not in ([],['--full']):
        raise SystemExit('usage: python -B verify.py [--full]')
    verify('--full' in sys.argv)
