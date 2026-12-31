# SPDX-License-Identifier: MIT
"""Rebuild and run both proof checks in a fresh directory."""
from pathlib import Path
import argparse
from datetime import datetime
import json
import lzma
import os
import shutil
import subprocess
import sys
import tempfile
from Audit import HOME,INPUT,LIMITS,WIDTH,ROW,stats,chunks,audit

def run(command,*,output=None,allowed=(0,),where=None):
    c=list(map(str,command))
    print(datetime.now().isoformat(timespec="seconds"),*c,flush=True)
    p=subprocess.run(c,cwd=where,stdout=output,check=False)
    if p.returncode not in allowed:raise RuntimeError((p.returncode,c))
    return p.returncode

def build(work,compiler,engine):
    ext=".exe" if os.name=="nt" else ""
    sources={"generate":"gen.cpp","orbits":"orbits.cpp",
        "first":"cover6/cover.cpp","second":"replay/Replay.cpp","armtable":"cover6/table.cpp"}
    exe={}
    for name,filename in sources.items():
        if name in LIMITS and name not in engine:continue
        exe[name]=work/(name+ext)
        flags=["-std=c++20","-O3","-fopenmp","-march=native"]
        if os.name=="nt":flags+=["-Wl,--stack,33554432"]
        run([compiler,*flags,HOME/"Code"/filename,"-o",exe[name]])
    run([sys.executable,"-B",HOME/"Code"/"armcheck.py",exe["armtable"]])
    return exe

def check_list(work,exe,group):
    path=work/(group+".txt")
    side=INPUT[group][0]
    with path.open("wb") as out:run([exe["generate"],side],output=out)
    data=path.read_bytes().replace(b"\r\n",b"\n")
    recorded=(HOME/"Recorded"/(group+".txt.xz")).read_bytes()
    assert lzma.decompress(recorded)==data
    (work/(group+".txt.xz")).write_bytes(recorded)
    run([exe["orbits"],path,side])
    return path

def block(work,exe,engine,group,chunk,lo,hi,threads,limit,previous):
    # Stage 1 reads a consecutive interval. Later stages read the *full*
    # unsolved list from the preceding stage. An empty step does no work.
    if previous==[]:
        return dict(input=[],report=[
            "index 6 layouts 0 roots 0 paired-star cases 0 failures 0",
            "calls 0","no refinements","max explicit 0 max depth 0"])
    path=work/(group+".txt")
    rows=None
    if previous is not None:
        assert all(ROW.fullmatch(r) for r in previous)
        rows=sorted(previous,key=lambda s:(int(s.split()[1]),int(s.split()[3])))
        path=work/(engine+"-"+chunk+"-"+str(limit)+".in")
        path.write_text("\n".join(rows)+"\n",encoding="ascii")
        lo,hi=0,len(rows)
    result=work/(engine+"-"+chunk+"-"+str(limit)+".out")
    with result.open("wb") as out:
        rc=run([exe[engine],path,INPUT[group][0],threads,lo,hi,limit,1000000],output=out,allowed=(0,1))
    raw=result.read_text(encoding="ascii").splitlines()
    d=raw[-4].split()
    assert rc==int(int(d[-1])!=0)
    stats(raw,hi-lo,hi-lo if rows is not None else int(d[5]))
    return dict(input=rows,report=raw)

def run_engine(work,exe,engine,jobs,smoke):
    with (work/(engine+".jsonl")).open("x",encoding="ascii") as out:
        for group in INPUT:
            for chunk,lo,hi in chunks(group):
                stages=[]
                left=None
                if smoke:hi=min(hi,lo+25)
                for limit in LIMITS[engine]:
                    piece=block(work,exe,engine,group,chunk,lo,hi,jobs,limit,left)
                    stages.append(piece)
                    left=piece["report"][:-4]
                assert not left,(chunk,left[:2])
                out.write(json.dumps(dict(chunk=chunk,stages=stages),separators=(",",":"))+"\n")
                out.flush()
                if smoke:break
    # Small cases exhibiting the two additional fallback rules.
    with (work/(engine+"-diagnostics.txt")).open("wb") as out:
        run([exe[engine],HOME/"Code"/"Examples.in",6,1,0,-1,20000,1000000],output=out)
    e=(work/(engine+"-diagnostics.txt")).read_text(encoding="ascii").splitlines()
    d,_,_=stats(e,6,6)
    assert d["remaining"]==0 and d["tait"]>=5

def main():
    p=argparse.ArgumentParser(description=__doc__)
    actions=p.add_mutually_exclusive_group(required=True)
    actions.add_argument("--full",action="store_true",help="All layouts and all derivations")
    actions.add_argument("--sample",action="store_true",help="Both full enumerations, 25 layouts on each side and six diagnostics")
    p.add_argument("--engine",choices=["first","second","both"],default="both")
    p.add_argument("--compiler",default="g++")
    p.add_argument("--jobs",type=int,default=4)
    p.add_argument("--work",type=Path,help="Parent directory for fresh build and run files")
    a=p.parse_args()
    assert a.jobs>=1
    assert shutil.which(a.compiler),a.compiler
    os.environ["OMP_STACKSIZE"]="32M"
    engines=("first","second") if a.engine=="both" else (a.engine,)
    work=Path(tempfile.mkdtemp(dir=a.work or HOME,prefix="Run-")).resolve()
    print("Run files",work,flush=True)
    run([sys.executable,"-B","Verify.py"],where=HOME/"Dependencies"/"SmallPorts")
    exe=build(work,a.compiler,engines)
    for group in INPUT:check_list(work,exe,group)
    for engine in engines:run_engine(work,exe,engine,a.jobs,a.sample)
    if a.full:
        audit(work,engines)
        print("FULL PASS:",*engines)
    else:
        print("SAMPLE PASS only. Use --full for all proof derivations.")
if __name__=="__main__":main()

