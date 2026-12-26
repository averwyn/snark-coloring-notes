"""Reproduce finite tests. Python 3.10+. Pass --full to include the C++ searches."""
from pathlib import Path
import argparse, os, subprocess, sys, tempfile
here=Path(__file__).resolve().parent

def run(argv, wd, echo=True):
    p=subprocess.run(argv,cwd=wd,stdout=subprocess.PIPE)
    out=p.stdout.decode("utf-8").replace("\r\n","\n")
    if echo or p.returncode:print(out,end="",flush=True)
    p.check_returncode()
    return out.splitlines()

def check(ok, message):
    if not ok:raise ValueError(message)

def python(name, log=None, part=False):
    f=here/name
    print("==",name,flush=True)
    out=run([sys.executable,"-X","utf8","-B",f.name],f.parent)
    if log:
        raw=(f.parent/log).read_text("utf8").splitlines()
        check(out==raw if not part else "\n".join(out) in "\n".join(raw),"log mismatch in "+name)

def cpp(name, log):
    src=here/name
    print("==",name,flush=True)
    with tempfile.TemporaryDirectory()as d:
        exe=Path(d)/("test.exe" if os.name=="nt" else "test")
        run([os.environ.get("CXX","g++"),"-std=c++20","-O3","-march=native",
             "-Wall","-Wextra",src.name,"-o",str(exe)],src.parent,False)
        out=run([str(exe)],src.parent)
        ref=(src.parent/log).read_text("utf8").splitlines()
        check(out and "\n".join(out) in "\n".join(ref),"log mismatch in "+name)

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--full",action="store_true",help="also run the ring, bank and rooted block verifiers")
    args=parser.parse_args()
    python("pairs/release/verify.py","verified.txt")
    for script in ("Extra","Rings","Prescribed","Virtual","Recursive"):
        python("pairs/supplement/"+script+".py")
    python("ranks/PathRanks.py","path-ranks.txt")
    python("ranks/SwitchLeaves.py","switch-leaves.txt")
    python("ranks/RoutesExample.py","routes-example.txt")
    python("ranks/QualifyingLeaves.py","qualifying-leaves.txt")
    python("cycles.py")
    python("blocks/bridge.py","verified.txt",True)
    python("blocks/tables.py","verified.txt",True)
    python("rings/ringrows.py","log.txt",True)
    python("examples.py")
    python("plain/check.py","verified.txt")
    python("ports.py")
    python("instances.py")
    print("All Python checks passed.",flush=True)
    if args.full:
        cpp("rings/rings.cpp","log.txt")
        print("== banks/cactus.py --catalogue",flush=True)
        records=run([sys.executable,"-X","utf8","-B","cactus.py","--catalogue"],here/"banks")
        ref=[line for path in ("banks/cactus.txt","plain/catalogue.txt")
             for line in (here/path).read_text("utf8").splitlines()]
        check(records==ref,"bank and catalogue record comparison")
        cpp("blocks/blocks.cpp","verified.txt")
        print("All C++ checks passed.",flush=True)
