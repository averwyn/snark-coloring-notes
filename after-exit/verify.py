# SPDX-License-Identifier: MIT
"""Repeat every local test, plus small or full independent graph audits."""
import argparse, hashlib, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TESTS = ('Root','MarkedAdjacent','RepeatedW','NegativeY','PositiveW','PositiveD',
         'ThreeShared','TwoShared','Distinct','ExtraCapacity','EvenDirected','Zone',
         'MarkedP','FiveContacts','AdjacentOnePair','TripleContacts','DualContacts',
         'PositiveBC','Transfer','AuditCaps','AuditDual')
LIMITS = {'CheckR':(9,12),'CheckAdjacent':(10,14),'ExteriorV':(8,11)}

def record(name, bound=None):
    # Isolated interpreter. Only this package is added to its import path.
    program = ("import runpy,sys;sys.path.insert(0,'.');sys.argv=sys.argv[1:];"
               "runpy.run_path(sys.argv[0],run_name='__main__')")
    command = [sys.executable,'-I','-B','-X','utf8','-c',program,name+'.py']
    if bound is not None:
        command.append(str(bound))
    return subprocess.run(command,cwd=ROOT,check=True,stdout=subprocess.PIPE,
                          text=True,encoding='utf8').stdout.splitlines()

def main():
    if not __debug__ or sys.version_info < (3,10):
        raise SystemExit('Use Python 3.10 or newer with assertions enabled.')
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--full',action='store_true',help='use the larger order bounds')
    opt = ap.parse_args()
    seen = set()
    for row in (ROOT/'SHA256SUMS').read_text(encoding='utf8').splitlines():
        digest,name = row.split('  ',1)
        if Path(name).name != name or name in seen:
            raise SystemExit('Unexpected or repeated path in manifest')
        seen.add(name)
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest()!=digest:
            raise SystemExit('Checksum mismatch in '+name)
    must = {p.name for p in ROOT.iterdir() if p.suffix == '.py'}
    if not must <= seen:
        raise SystemExit('Unlisted source files: '+str(sorted(must-seen)))
    print('Checked',len(seen),'file checksums.',flush=True)
    def compare(name, bound=None):
        identifier = name + (str(bound) if bound else '')
        actual = record(name,bound)
        expected = (ROOT/(identifier+'.txt')).read_text(encoding='utf8').splitlines()
        if actual != expected:
            raise SystemExit('Output mismatch in '+identifier+'\n'+'\n'.join(actual[:25]))
        print(identifier,'passed.',flush=True)
        return ['== '+identifier]+actual
    trace = []
    for name in TESTS:
        trace.extend(compare(name))
    for name,(short,full) in LIMITS.items():
        trace.extend(compare(name,short))
    if trace != (ROOT/'verified.txt').read_text(encoding='utf8').splitlines():
        raise SystemExit('Quick aggregate mismatch')
    if opt.full:
        for name,(short,full) in LIMITS.items():
            trace.extend(compare(name,full))
        if trace != (ROOT/'verified-full.txt').read_text(encoding='utf8').splitlines():
            raise SystemExit('Full aggregate mismatch')
    print('Reproduced',len(TESTS),'local test records and',
          '6' if opt.full else '3','audits. OK')

if __name__ == '__main__':
    main()
