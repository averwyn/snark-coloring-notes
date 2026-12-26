"""Rebuild the C++ checkers and verify the stored certificates. No SAT solver."""
from pathlib import Path
import os, subprocess, sys, tempfile

def run(argv,output=None):
    print('Running',*argv,flush=True)
    return subprocess.run(argv,check=True,stdout=output)

def compare(args,target):
    p=run(args,subprocess.PIPE).stdout.decode('ascii').splitlines()
    if p!=Path(target).read_text('ascii').splitlines():
        raise ValueError('Mismatch in '+target)
    print('Matched',len(p),'lines of',target,flush=True)

if __name__=='__main__':
    if sys.argv[1:] not in ([],['--quick']):raise SystemExit('python run.py [--quick]')
    os.chdir(Path(__file__).resolve().parent)
    with tempfile.TemporaryDirectory() as folder:
        def program(stem):
            exe=Path(folder)/(stem+'.exe')
            run([os.getenv('CXX','g++'),'-O3','-std=c++20',stem+'.cpp','-o',exe])
            return str(exe)
        if '--quick' not in sys.argv:
            compare([program('seed5'),'18'],'seed5.txt')
        compare([program('relay'),'seed5.txt'],'profiles.txt')
        run([sys.executable,'-B','verify.py'])
        for name in ('check','triples'):
            run([sys.executable,'-B','petersen/'+name+'.py'])
        checker=program('rup')
        for t in ('tetrahedron','bipartite','prism'):
            run([checker,t+'.cnf',t+'.rup'])
        print('Passed',('with supplied seeds' if '--quick' in sys.argv else 'including seed enumeration'))
