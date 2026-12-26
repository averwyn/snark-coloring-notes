"""Rebuild the local tables, witnesses, DIMACS formulas and check the RUP traces."""
from pathlib import Path
import os, subprocess, sys, tempfile

def run(argv,**kw):
    print('Running',*argv,flush=True)
    return subprocess.run(argv,check=True,**kw)

if __name__=='__main__':
    os.chdir(Path(__file__).resolve().parent)
    if sys.argv[1:] not in ([],['--local']):raise SystemExit('python run.py [--local]')
    s=run([sys.executable,'-B','tables.py'],stdout=subprocess.PIPE).stdout.decode('ascii')
    if s.splitlines()!=Path('tables.txt').read_text('ascii').splitlines():
        raise ValueError('local tables differ')
    print(s,end='')
    for name in ('shortcheck','witness','certificates'):
        run([sys.executable,'-B',name+'.py'])
    if '--local' not in sys.argv:
        with tempfile.TemporaryDirectory() as tmp:
            exe=Path(tmp)/'rup.exe'
            run([os.getenv('CXX','g++'),'-std=c++20','-O3','rup.cpp','-o',exe])
            for n in (56,80,202):
                for tag in ('p4','tait'):
                    s=f'G{n}-{tag}'
                    run([exe,s+'.cnf',s+'.rup'])
            # The empty clause alone is not an acceptable certificate here.
            bad=Path(tmp)/'bad.rup'
            bad.write_bytes(b'0\n')
            neg=subprocess.run([exe,'G56-p4.cnf',bad],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
            if neg.returncode!=1 or b'RUP violation' not in neg.stderr:
                raise ValueError('negative control failed')
            print('Invalid proof rejected.')
    print('Local checks passed.' if '--local' in sys.argv else 'All checks passed.')
