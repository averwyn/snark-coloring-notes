"""Replay the new checks. The nested predecessor has its own driver."""
from pathlib import Path
import hashlib, subprocess, sys
ROOT=Path(__file__).resolve().parent
TESTS=("Layouts","Boundary","BranchDefect","Saturated","Literal","Three","Examples","Central","OneNear","Peel","BridgeExamples")
def results(name):
    return subprocess.run([sys.executable,"-I","-B","-X","utf8","-c",
        "import runpy,sys;sys.path.insert(0,'.');runpy.run_path(sys.argv[1],run_name='__main__')",
        name+".py"],cwd=ROOT,text=True,stdout=subprocess.PIPE,check=True,encoding='utf-8').stdout.splitlines()
def main():
    if sys.version_info<(3,10) or not __debug__:raise SystemExit("Use Python 3.10+ with assertions enabled.")
    listed=(ROOT/'SHA256SUMS').read_text(encoding='utf-8').splitlines()
    for row in listed:
        signature,name=row.split('  ',1)
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest()!=signature:
            raise SystemExit("Checksum mismatch in "+name)
    print("Manifest matches",len(listed),"files.")
    records=[]
    for name in TESTS:
        actual=results(name)
        if actual!=(ROOT/(name+'.txt')).read_text(encoding='utf-8').splitlines():
            raise SystemExit("Output mismatch in "+name)
        print(name, "passed.",flush=True)
        records+=["== "+name+".py"]+actual
    if records!=(ROOT/'verified.txt').read_text(encoding='utf8').splitlines():
        raise SystemExit("Aggregate mismatch")
    print("Reproduced all",len(TESTS),"test records and the aggregate.")
if __name__=="__main__":main()

