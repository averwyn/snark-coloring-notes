# SPDX-License-Identifier: MIT
"""Regenerate and check every layout and run the recursive cover in a temporary tree."""
from pathlib import Path
import argparse
import os
import shutil
import subprocess
import sys
import tempfile

if not __debug__:
    raise SystemExit("Assertions must be enabled.")
HERE=Path(__file__).resolve().parent
suffix=".exe" if os.name=="nt" else ""
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument("--jobs",type=int,default=4,help="OpenMP threads (default 4)")
parser.add_argument("--index",type=int,choices=(3,4,5),nargs="+",default=[3,4,5])
parser.add_argument("--audit",action="store_true",help="include differential, mutation and finite local cross-checks")
parser.add_argument("--serial",action="store_true",help="compile without OpenMP")
args=parser.parse_args()
if args.jobs<1:
    parser.error("--jobs must be positive")
cxx=os.environ.get("CXX","g++")
env=dict(os.environ, CHECK_TAIT_UP_TO="8",PYTHONDONTWRITEBYTECODE="1")
names={3:"three.txt",4:"four.txt",5:"layouts.txt"}
counts={3:(227,1360,0),4:(833,6170,0),5:(15398,189770,1)}
macros={3:"INDEX_THREE",4:"INDEX_FOUR",5:"INDEX_FIVE"}
def run(*cmd,output=None):
    withlog=output is not None
    print(">"," ".join(Path(str(s)).name for s in cmd),flush=True)
    r=subprocess.run([str(s) for s in cmd],cwd=work,env=env,check=True,
                     stdout=subprocess.PIPE if withlog else None)
    if withlog:
        output.write_bytes(r.stdout)

def py(script,*params):
    run(sys.executable,"-B",script,*params)

def build(src,name,*more):
    exe=work/(name+suffix)
    flags=["-std=c++20","-O3","-D_GLIBCXX_ASSERTIONS"]
    if os.name=="nt":
        flags+=["-Wl,--stack,33554432"]
    run(cxx,*flags,*more,src,"-o",exe)
    return exe

def rows(path):
    return path.read_text(encoding="ascii").splitlines()

def process(b):
    print("Bipartite index",b,flush=True)
    layout=names[b]
    new=work/layout
    if b==5:
        gen=build("layouts.cpp","layouts")
        run(gen,output=new)
    else:
        py({3:"three.py",4:"four.py"}[b])
    assert rows(new)==rows(HERE/layout),f"Input differs at index {b}"
    if b==5:
        auditor=build("check_layouts.cpp","check_layouts")
        run(auditor,layout)
        if args.audit:
            py("test_audit.py",auditor,layout)
    elif b==4:
        py("check_four.py",layout,*(["--mutations"] if args.audit else []))
    else:
        py("check_three.py",layout)
    flags=[] if args.serial else ["-fopenmp"]
    exe=build("cover.cpp","cover"+str(b),"-D"+macros[b],*flags)
    rec=work/("coverage"+str(b)+".txt")
    run(exe,layout,args.jobs,output=rec)
    report=rows(rec)
    print("\n".join(report),flush=True)
    l,m,e=counts[b]
    assert len(report)==4 and report[0]==f"index {b} layouts {l} roots {m} paired-star cases {e} failures 0"
    return m,e

with tempfile.TemporaryDirectory(prefix="idx-") as tmp:
    work=Path(tmp).resolve()
    for pattern in ("*.cpp","*.hpp","*.py"):
        for f in HERE.glob(pattern):
            shutil.copyfile(f,work/f.name)
    print("Python",sys.version.split()[0],flush=True)
    print(subprocess.check_output([cxx,"--version"],text=True).splitlines()[0],flush=True)
    if args.audit:
        for name in ("CheckBonds.py","CheckSplits.py","CheckTables.py","CheckSubstitution.py"):
            py(name)
    results=[process(b) for b in sorted(set(args.index))]
    total=sum(m for m,e in results)
    exceptional=sum(e for m,e in results)
    print(f"Verified {total-exceptional} roots by the cover. Reserved {exceptional} for the paired-star proof.",flush=True)
    print("All requested checks passed.",flush=True)
