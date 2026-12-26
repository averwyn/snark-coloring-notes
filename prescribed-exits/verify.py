"""Reproduce the marked-block results. Python 3.10 or newer. Keep assertions enabled."""
import argparse
import os
from pathlib import Path
import sys
import tempfile
from subprocess import run

root=Path(__file__).resolve().parent
def need(x,msg):
    if not x:raise RuntimeError(msg)
def execute(cmd,cwd):
    p=run(cmd,cwd=cwd,stdout=-1,encoding='utf8',errors='replace')
    print(p.stdout,end='',flush=True)
    p.check_returncode()
    return p.stdout.splitlines()
def py(name,*args,log=None):
    f=root/name
    print('==',name,flush=True)
    result=execute([sys.executable,'-B','-X','utf8',f.name,*args],f.parent)
    if log:
        need(result==(f.parent/log).read_text("utf8").splitlines(),name+" log mismatch")
def cpp(name,*args,log=None,last=None):
    src=root/name
    print('==',name,*args,flush=True)
    with tempfile.TemporaryDirectory()as d:
        exe=Path(d)/('check.exe'if os.name=='nt'else'check')
        command=[os.environ.get('CXX','g++'),'-O3','-march=native','-std=c++20','-pthread',
                 '-Wall','-Wextra',src.name,'-o',str(exe)]
        run(command,cwd=src.parent,check=True)
        result=execute([str(exe),*args],src.parent)
        if log:need(result==(src.parent/log).read_text('utf8').splitlines(),name+' log mismatch')
        if last:need(result and last in result[-1],name+' last line')
        return result
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--full',action='store_true',help='include all C++ checks, including the long enumerations')
    p.add_argument('--cert',action='store_true',help='include the independent UNSAT check and the width proof')
    p.add_argument('--jobs',type=int,default=4,choices=range(1,33))
    a=p.parse_args()
    need(__debug__,'keep assertions enabled')
    need((root/'obstruction/G60.txt').read_bytes()==(root/'routes/candidate60.txt').read_bytes(),'graph mismatch')
    py('obstruction/check.py',log='verified.txt')
    py('obstruction/series.py')
    py('obstruction/projection.py')
    py('obstruction/clauses.py')
    py('routes/Guards.py',log='guards-verified.txt')
    py('routes/BipartiteN.py',log='n-verified.txt')
    py('routes/MixedN.py',log='mixed-n-verified.txt')
    py('routes/Dense.py',log='dense-verified.txt')
    py('routes/Subdivided.py',log='subdivided-verified.txt')
    py('routes/Insertions.py',log='insertions-verified.txt')
    py('ring/Witness56.py')
    py('frames/Tables.py','../tables/profiles.txt','../tables/seed218.txt','../tables/a14.txt')
    print('Python checks passed.',flush=True)
    if a.cert or a.full:
        cpp('obstruction/rup.cpp','bad7.cnf','bad7.rup',last='7853 RUP additions through empty clause')
        cpp('width.cpp',last='generated 140616, end tests 134')
    if a.full:
        cpp('ports/check.cpp',log='verified.txt')
        cpp('frames/Closure.cpp','--full',log='full.txt',last='All checks passed.')
        cpp('cover.cpp','14',str(a.jobs),log='cover.txt',last='certification calls.')
        residual=cpp('order18.cpp',str(a.jobs),log='order18.txt',last='Order 18 residual cases passed.')
        need(cpp('audit.cpp')==residual[:2],'residual count mismatch')
        cpp('ring/Six.cpp','--full',log='full.txt',last='All checks passed.')
        cpp('alternate/Larger.cpp',log='verified.txt',last='All checks passed.')
        print('All C++ checks passed.',flush=True)
if __name__=='__main__':main()
