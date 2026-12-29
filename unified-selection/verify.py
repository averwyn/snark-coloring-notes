# SPDX-License-Identifier: MIT
"""Verify the supplied manifest, then run the finite checks in new processes."""
from pathlib import Path
from hashlib import sha256
from argparse import ArgumentParser
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SCRIPTS = ("Rank.py", "Select.py", "Optimal.py", "Prism.py", "PairPoles.py")


def hashes():
    rows = (HERE / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    seen = set()
    for line in rows:
        digest, name = line.split("  ", 1)
        assert name not in seen and Path(name).name == name
        seen.add(name)
        assert sha256((HERE / name).read_bytes()).hexdigest() == digest, name
    assert set(SCRIPTS) | {"UnifiedSelection.pdf","UnifiedSelection.tex","Ring160.txt",
                           "Affine.py","check.cpp","run.py","EdgeReplay.txt"} <= seen
    print("File checks passed:", len(seen), flush=True)


if __name__ == "__main__":
    if not __debug__ or sys.version_info < (3,10):
        raise SystemExit("Use Python 3.10+ with assertions enabled.")
    parser = ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--hashes-only", action="store_true")
    group.add_argument("--tests-only", action="store_true", help="skip the file manifest on an edited copy")
    parser.add_argument("--with-poles",action="store_true",help="also compile and check the two-terminal supplement")
    args = parser.parse_args()
    if not args.tests_only:
        hashes()
    if not args.hashes_only:
        for script in SCRIPTS:
            print("\n==", script, "==", flush=True)
            subprocess.run([sys.executable, "-B", script], cwd=HERE, check=True)
        if args.with_poles:
            subprocess.run([sys.executable, "-B","run.py"], cwd=HERE,check=True)
        print("All finite checks passed.")
