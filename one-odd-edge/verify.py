"""Reproduce the finite checks for One exceptional edge after deleting an exit."""
import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
TESTS = ('Moments','OneEdge','Near','Critical','Region','AuditRegion','Examples',
         'TailAudit','TailPaths','EvenChecks','EvenSmall','CoreFour')

def check(cmd, record):
    lines = subprocess.run(cmd, cwd=ROOT, text=True, stdout=subprocess.PIPE,
                           check=True, encoding='utf-8').stdout.splitlines()
    expected = (ROOT / record).read_text(encoding='utf-8-sig').splitlines()
    if lines != expected:
        raise SystemExit(f'Output differs from {record}\n'+ '\n'.join(lines))
    print('\n'.join(lines),flush=True)

def main():
    if not __debug__ or sys.version_info < (3,10):
        raise SystemExit('Use Python 3.10+ with assertions enabled.')
    parser = argparse.ArgumentParser()
    parser.add_argument('--full', action='store_true',help='also compile and run the bounded enumeration')
    parser.add_argument('--workers',type=int, choices=range(1,33), default=4)
    args=parser.parse_args()
    files=(ROOT/'SHA256SUMS').read_text(encoding='utf-8').splitlines()
    for line in files:
        h,name=line.split('  ',1)
        if Path(name).name != name or hashlib.sha256((ROOT/name).read_bytes()).hexdigest()!=h:
            raise SystemExit(f'Manifest mismatch for {name}')
    print(f'Manifest matches {len(files)} files.',flush=True)
    for name in TESTS:
        print('== '+name+'.py',flush=True)
        check([sys.executable,'-B',name+'.py'],name+'.txt')
    print('All Python checks passed.',flush=True)
    if args.full:
        with tempfile.TemporaryDirectory() as tmp:
            exe=Path(tmp)/('both.exe' if os.name=='nt' else 'both')
            subprocess.run([os.environ.get('CXX','g++'),'-std=c++20','-O3',
                            str(ROOT/'Both.cpp'),'-o',str(exe)],check=True)
            print('== Both.cpp',flush=True)
            check([str(exe),'10',str(args.workers)],'both.txt')
        print('Bounded enumeration passed.',flush=True)

if __name__=='__main__':
    main()
