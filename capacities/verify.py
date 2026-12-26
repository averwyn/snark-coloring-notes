"""Command-line entry point for the five-vertex certificates."""
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse,os,subprocess,sys
BASE=Path(__file__).resolve().parent
def run(*args):
    subprocess.run(args,check=True,cwd=BASE)
def py(name,*args):
    print('Checking',name,*args,flush=True)
    run(sys.executable,'-B',BASE/name,*args)
def compiled(name,*args):
    print('Checking',name,*args,flush=True)
    with TemporaryDirectory() as d:
        x=Path(d)/(name+'.exe')
        run(os.environ.get('CXX','g++'),'-std=c++20','-O3',BASE/(name+'.cpp'),'-o',x)
        run(x,*args)
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full',action='store_true',help='also regenerate all seeds, closure and frames, and run secondary verifiers')
    parser.add_argument('--frames',action='store_true',help='regenerate four-terminal frames')
    parser.add_argument('--twenty',action='store_true',help='also run the separate order-20 calculation')
    parser.add_argument('--python-only',action='store_true',help='omit the C++ checks')
    args=parser.parse_args()
    if args.python_only and (args.full or args.twenty or args.frames):
        parser.error('Incompatible choices')
    path=BASE/'profiles.txt'
    table=path.read_text('ascii').splitlines()
    if len(table)!=131 or sum(x.split()[0]=='1' for x in table)!=73:
        raise ValueError('expected 131 records, 73 Tait')
    for sub in ('closure','paths','petersen'):
        if table!=(BASE/sub/'profiles.txt').read_text('ascii').splitlines():
            raise ValueError('different table in '+sub)
    if not __debug__ or sys.flags.optimize or os.environ.get('PYTHONOPTIMIZE'):
        raise ValueError('Enable Python assertions for these checks')
    for f in ('seed5.txt','seed5.cpp'):
        if (BASE/'closure'/f).read_bytes()!=(BASE/'fullseeds'/f).read_bytes():
            raise ValueError('inconsistent seed inputs')
    py('example.py')
    py('partition.py')
    py('fullseeds/check.py')
    py('paths/check.py',path)
    py('cuts/snark26.py')
    py('cuts/local_check.py')
    py('cuts/six_check.py')
    py('petersen/fastverify.py',path)
    if not args.python_only:
        compiled('factors',path)
        with TemporaryDirectory() as d:
            f=BASE/'fullseeds'
            prog=Path(d)/'export.exe'
            run(os.environ.get('CXX','g++'),'-std=c++20','-O3',f/'export.cpp','-o',prog)
            p=subprocess.run([prog,f/'seed5.txt'],capture_output=True,check=True,cwd=d)
            if p.stdout.decode('ascii').splitlines()!=(f/'seed218.txt').read_text('ascii').splitlines():
                raise ValueError('export mismatch')
            print('Rebuilt 218 seed relations.',flush=True)
    if args.full:
        py('petersen/verify.py',path)
        py('closure/run.py','--full')
    if args.full or args.frames:
        compiled('frames',path)
    if args.twenty:
        py('twenty/run.py')
    print('All requested checks passed.',flush=True)
if __name__=='__main__':main()
