# SPDX-License-Identifier: MIT
"""Check the package contents and rerun the indicated verifications."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise SystemExit("Run Python with assertions enabled.")

HERE=Path(__file__).resolve().parent
parser=ArgumentParser(description=__doc__)
modes=parser.add_mutually_exclusive_group()
modes.add_argument("--hashes-only",action="store_true",help="only check the manifest and local file hashes")
modes.add_argument("--supplements",action="store_true",help="run the three supplements without the C++ bound-five check")
parser.add_argument("--jobs",type=int,default=4,help="worker count for the C++ check")
args=parser.parse_args()
if args.jobs<=0:parser.error("jobs must be positive")


def hashes(directory):
    entries=(directory/"SHA256SUMS").read_text(encoding="utf-8").splitlines()
    for line in entries:
        digest,file=line.split("  ",1)
        path=directory/file
        assert path.is_file() and sha256(path.read_bytes()).hexdigest()==digest,file
    print("Verified",len(entries),"hashes in",directory.name,flush=True)


def run(folder,*params):
    print("Running",folder,*params,flush=True)
    subprocess.run([sys.executable,"-B",*params],cwd=HERE/folder,check=True)


for folder in ("ThroughFive","ParityDistance","FlowCriterion","OneSide"):
    hashes(HERE/folder)
hashes(HERE)
if not args.hashes_only:
    if not args.supplements:
        run("ThroughFive","verify.py","--jobs",str(args.jobs),"--audit")
    run("ParityDistance","VerifyDistance.py")
    run("ParityDistance","AuditDistance.py")
    run("FlowCriterion","verify_flow.py")
    run("FlowCriterion","verify_flow.py","--read","witness1400.txt")
    run("FlowCriterion","CrossCheckFlow.py")
    run("OneSide","CheckLeaf.py")
    run("OneSide","AuditLeaf.py","OneSide.md")
    run("OneSide","TestRank.py")
    run("OneSide","Obstruction.py")
print("All selected checks passed.")
